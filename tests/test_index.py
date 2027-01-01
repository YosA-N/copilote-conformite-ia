"""Offline tests for the search index, with the fake embedding model and a temporary Chroma database."""

import pytest

from chromadb.api.models.Collection import Collection

from compliance_copilot.index import IndexNotReadyError, build_index, open_collection, read_manifest, search


def test_build_stores_every_chunk_with_its_metadata(chunks_file, tmp_path, fake_embedder):
    index_dir = tmp_path / "index"

    report = build_index(chunks_file, index_dir, fake_embedder)

    assert (report.status, report.chunk_count) == ("built", 6)
    stored = open_collection(index_dir).get(ids=["gdpr:art_37"], include=["metadatas", "documents"])
    metadata = stored["metadatas"][0]
    assert metadata["regulation"] == "RGPD"
    assert metadata["unit_type"] == "article"
    assert metadata["number"] == "37"
    assert metadata["title"] == "Désignation du délégué à la protection des données"
    assert metadata["chapter"] == "Chapitre IV — Responsable du traitement et sous-traitant"
    assert metadata["source_url"].endswith("#art_37")
    assert metadata["version_date"] == "2016-05-04"
    assert "part" not in metadata  # empty fields are left out: Chroma refuses None
    assert stored["documents"][0].startswith("RGPD — règlement (UE) 2016/679 — Article 37")
    assert read_manifest(index_dir)["chunk_count"] == 6


def test_unchanged_corpus_is_not_embedded_again(chunks_file, tmp_path, fake_embedder):
    index_dir = tmp_path / "index"
    build_index(chunks_file, index_dir, fake_embedder)
    calls_after_first_build = fake_embedder.calls

    report = build_index(chunks_file, index_dir, fake_embedder)

    assert report.status == "unchanged"
    assert fake_embedder.calls == calls_after_first_build


def test_changed_corpus_or_model_rebuilds_the_index(chunks_file, tmp_path, fake_embedder, other_model_embedder):
    index_dir = tmp_path / "index"
    build_index(chunks_file, index_dir, fake_embedder)
    lines = chunks_file.read_text(encoding="utf-8").splitlines()
    chunks_file.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")  # one chunk less

    assert build_index(chunks_file, index_dir, fake_embedder).status == "built"
    assert open_collection(index_dir).count() == 5

    assert build_index(chunks_file, index_dir, other_model_embedder).status == "built"
    assert read_manifest(index_dir)["embedding_model"] == "other-model"


def test_search_returns_the_closest_chunks_first(chunks_file, tmp_path, fake_embedder):
    index_dir = tmp_path / "index"
    build_index(chunks_file, index_dir, fake_embedder)

    # the fake model only counts words: the question uses words that only article 37 contains
    results = search("désignation délégué", index_dir, fake_embedder, k=3)

    assert [result.rank for result in results] == [1, 2, 3]
    assert results[0].id == "gdpr:art_37"
    assert results[0].metadata["source_url"].endswith("#art_37")
    scores = [result.score for result in results]
    assert scores == sorted(scores, reverse=True)
    assert all(-1 <= score <= 1 for score in scores)


def test_search_refuses_an_index_built_with_another_model(chunks_file, tmp_path, fake_embedder, other_model_embedder):
    index_dir = tmp_path / "index"
    build_index(chunks_file, index_dir, fake_embedder)

    with pytest.raises(IndexNotReadyError, match="other-model"):
        search("DPO", index_dir, other_model_embedder)


def test_search_without_index_says_what_to_do(tmp_path, fake_embedder):
    with pytest.raises(IndexNotReadyError, match="build_index"):
        search("DPO", tmp_path / "missing", fake_embedder)


@pytest.mark.parametrize("mode", ["vector", "hybrid"])
def test_a_chunk_that_the_approximate_index_forgets_is_still_found(index_dir, fake_embedder, monkeypatch, mode):
    """Chroma's index (HNSW) sometimes misses a true candidate, not the same from one launch to the next
    (eval/results_v10.md, section 5): the search compares the question with every chunk instead."""
    approximate = Collection.query

    def forgetful(self, *args, **kwargs):
        found = approximate(self, *args, **kwargs)
        return {key: [value[0][1:]] if value and key in ("ids", "distances") else value for key, value in found.items()}

    monkeypatch.setattr(Collection, "query", forgetful)

    assert search("désignation délégué", index_dir, fake_embedder, k=3, mode=mode)[0].id == "gdpr:art_37"


def test_the_search_order_is_the_cosine_similarity_with_every_chunk(index_dir, fake_embedder):
    question = "désignation du délégué à la protection des données"
    stored = open_collection(index_dir).get(include=["documents"])
    [asked], vectors = fake_embedder.embed([question]), fake_embedder.embed(stored["documents"])
    similarity = {i: sum(a * b for a, b in zip(asked, v)) for i, v in zip(stored["ids"], vectors)}

    results = search(question, index_dir, fake_embedder, k=6)

    assert [r.id for r in results] == sorted(similarity, key=lambda i: (-round(similarity[i], 6), i))
    assert [r.score for r in results] == pytest.approx([similarity[r.id] for r in results], abs=1e-6)


def test_chunks_at_the_same_distance_keep_a_fixed_order(index_dir, fake_embedder):
    """A question without any known word is at the same distance from every chunk: the order is that of the identifiers."""
    results = search("zzzz", index_dir, fake_embedder, k=6)

    tied = [r.id for r in results if r.score == pytest.approx(0.0, abs=1e-6)]
    assert tied == sorted(tied) and len(tied) > 1


def test_a_rebuilt_index_is_searched_with_its_new_vectors(chunks_file, index_dir, fake_embedder):
    assert search("désignation délégué", index_dir, fake_embedder, k=1)[0].id == "gdpr:art_37"
    lines = chunks_file.read_text(encoding="utf-8").splitlines()
    chunks_file.write_text("\n".join(line for line in lines if '"gdpr:art_37"' not in line) + "\n", encoding="utf-8")
    build_index(chunks_file, index_dir, fake_embedder)

    assert "gdpr:art_37" not in [r.id for r in search("désignation délégué", index_dir, fake_embedder, k=6)]


def test_an_empty_vector_never_wins_and_gives_no_warning(monkeypatch):
    import numpy as np

    from compliance_copilot import index

    class Collection:
        def get(self, include):
            return {"ids": ["empty", "close", "far"], "embeddings": [[0.0, 0.0], [2.0, 0.0], [0.0, 3.0]]}

    monkeypatch.setattr(index, "open_collection", lambda folder: Collection())
    manifest = {"corpus_sha256": "x", "embedding_model": "m", "built_at": "empty-vector-test"}
    with np.errstate(all="raise"):
        found = index.closest_chunks([1.0, 0.0], "folder", manifest, 3)
    assert list(found) == ["close", "empty", "far"] and found["close"] == 1.0 and found["empty"] == 0.0
