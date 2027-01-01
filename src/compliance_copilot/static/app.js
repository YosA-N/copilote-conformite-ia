/* Copilote de conformité — Client logic for the local FastAPI web page.
 * Security rule: every plain text from the server/user/model is written via textContent;
 * only answer_html and note.html (already escaped and allow-listed by compliance_copilot.web) use innerHTML.
 */

(function () {
  "use strict";

  const state = {
    busy: false,
    showPassages: false,
    statusData: null,
    lastQuestion: "",
    currentResult: null,
    activeSource: null, // number | "all"
    lawOpen: true,
    waitTimerId: null,
    waitStartMs: 0,
  };

  const els = {
    brandHome: document.getElementById("brand-home"),
    modeRemote: document.getElementById("mode-remote"),
    modeLocal: document.getElementById("mode-local"),
    statusToggle: document.getElementById("status-toggle"),
    statusDot: document.getElementById("status-dot"),
    statusPillText: document.getElementById("status-pill-text"),
    statusPopover: document.getElementById("status-popover"),
    readinessList: document.getElementById("readiness-list"),
    modeCaption: document.getElementById("mode-caption"),
    reliabilityText: document.getElementById("reliability-text"),
    togglePassages: document.getElementById("toggle-passages"),

    globalBanner: document.getElementById("global-banner"),
    globalBannerTitle: document.getElementById("global-banner-title"),
    globalBannerMessage: document.getElementById("global-banner-message"),
    globalBannerActions: document.getElementById("global-banner-actions"),

    viewHome: document.getElementById("view-home"),
    viewWait: document.getElementById("view-wait"),
    viewResult: document.getElementById("view-result"),

    homeModeTag: document.getElementById("home-mode-tag"),
    askForm: document.getElementById("ask-form"),
    questionInput: document.getElementById("question-input"),
    submitBtn: document.getElementById("submit-btn"),
    homeWaitHint: document.getElementById("home-wait-hint"),
    charCounter: document.getElementById("char-counter"),
    homePrivacy: document.getElementById("home-privacy"),
    homeReliability: document.getElementById("home-reliability"),
    homeChunkCount: document.getElementById("home-chunk-count"),
    regGrid: document.getElementById("reg-grid"),
    examplesList: document.getElementById("examples-list"),

    waitQuestion: document.getElementById("wait-question"),
    waitElapsed: document.getElementById("wait-elapsed"),
    waitStageLabel: document.getElementById("wait-stage-label"),
    waitUsual: document.getElementById("wait-usual"),
    waitProgressbar: document.getElementById("wait-progressbar"),
    waitProgressFill: document.getElementById("wait-progress-fill"),
    waitTimeline: document.getElementById("wait-timeline"),
    waitPrivacy: document.getElementById("wait-privacy"),

    resultStage: document.getElementById("result-stage"),
    resultSheetLabel: document.getElementById("result-sheet-label"),
    btnNewQuestion: document.getElementById("btn-new-question"),
    resultQuestion: document.getElementById("result-question"),
    summaryCapsule: document.getElementById("summary-capsule"),
    summaryItems: document.getElementById("summary-items"),
    btnToggleLaw: document.getElementById("btn-toggle-law"),
    resultCaution: document.getElementById("result-caution"),
    refusalBox: document.getElementById("refusal-box"),
    refusalTitle: document.getElementById("refusal-title"),
    refusalExplanation: document.getElementById("refusal-explanation"),
    btnRephrase: document.getElementById("btn-rephrase"),
    answerProse: document.getElementById("answer-prose"),
    alertsCard: document.getElementById("alerts-card"),
    alertsTitle: document.getElementById("alerts-title"),
    alertsList: document.getElementById("alerts-list"),
    notesStack: document.getElementById("notes-stack"),
    othersDrawer: document.getElementById("others-drawer"),
    othersSummary: document.getElementById("others-summary"),
    othersList: document.getElementById("others-list"),
    passagesDrawer: document.getElementById("passages-drawer"),
    passagesSummary: document.getElementById("passages-summary"),
    passagesList: document.getElementById("passages-list"),
    resultDisclaimer: document.getElementById("result-disclaimer"),
    resultMeta: document.getElementById("result-meta"),

    lawInspector: document.getElementById("law-inspector"),
    inspectorTitle: document.getElementById("inspector-title"),
    inspectorSub: document.getElementById("inspector-sub"),
    btnCloseLaw: document.getElementById("btn-close-law"),
    inspectorTabs: document.getElementById("inspector-tabs"),
    inspectorBody: document.getElementById("inspector-body"),
    inspectorFoot: document.getElementById("inspector-foot"),
    btnPrevSource: document.getElementById("btn-prev-source"),
    btnNextSource: document.getElementById("btn-next-source"),
    inspectorCounter: document.getElementById("inspector-counter"),

    citePopover: document.getElementById("cite-popover"),
    popoverPlace: document.getElementById("popover-place"),
    popoverTitle: document.getElementById("popover-title"),
    popoverQuote: document.getElementById("popover-quote"),

    bottomDock: document.getElementById("floating-bottom-dock"),
    bottomDockSources: document.getElementById("bottom-dock-sources"),
    bottomDockAlert: document.getElementById("bottom-dock-alert"),
    bottomDockLaw: document.getElementById("bottom-dock-law"),
    bottomDockTop: document.getElementById("bottom-dock-top"),
  };

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function frenchPunct(text) {
    return String(text || "").replace(/ ([?:;!])/g, "\u00a0$1");
  }

  function safeLink(url, label) {
    if (typeof url === "string" && url.startsWith("https://")) {
      const a = el("a", "", label);
      a.href = url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      return a;
    }
    return el("span", "", label);
  }

  function showView(name) {
    els.viewHome.hidden = name !== "home";
    els.viewWait.hidden = name !== "wait";
    els.viewResult.hidden = name !== "result";
    if (name !== "result") {
      els.bottomDock.hidden = true;
      document.body.classList.remove("dock-visible");
      hideCitePopover();
    }
    window.scrollTo({ top: 0, behavior: "instant" });
    updateBottomDockVisibility();
  }

  function setBusy(busy) {
    state.busy = busy;
    refreshControls();
  }

  function showBanner(title, message, options) {
    els.globalBannerTitle.textContent = title;
    els.globalBannerMessage.textContent = message;
    els.globalBannerActions.replaceChildren();
    if (options && options.offerRetry) {
      const retryBtn = el("button", "btn-subtle", "Réessayer");
      retryBtn.type = "button";
      retryBtn.addEventListener("click", () => modeControl.select(modeControl.view().mode));
      els.globalBannerActions.appendChild(retryBtn);
    }
    if (options && options.offerLocal && modeControl.view().mode === "remote") {
      const btn = el("button", "btn-subtle", "Passer sur cet ordinateur");
      btn.type = "button";
      btn.addEventListener("click", () => {
        hideBanner();
        switchMode("local");
      });
      els.globalBannerActions.appendChild(btn);
    }
    if (!options || !options.lockPage) {
      const closeBtn = el("button", "btn-subtle", "Fermer");
      closeBtn.type = "button";
      closeBtn.addEventListener("click", hideBanner);
      els.globalBannerActions.appendChild(closeBtn);
    }
    els.globalBanner.hidden = false;
  }

  function hideBanner() {
    els.globalBanner.hidden = true;
  }

  function updateCharCounter() {
    const max = (state.statusData && state.statusData.max_question_chars) || 600;
    const len = els.questionInput.value.length;
    els.charCounter.textContent = `${len} / ${max}`;
  }

  /* ------------------------------------------------------------
   * Status & Mode switching (rules in mode.js: the mode shown is always the mode used)
   * ------------------------------------------------------------ */
  const modeControl = window.createModeControl({
    initial: "remote",
    fetchStatus: async (mode) => {
      const res = await fetch(`/api/status?mode=${encodeURIComponent(mode)}`, {
        headers: { Accept: "application/json" },
      });
      return res.json();
    },
    onChange: renderMode,
  });

  function refreshControls() {
    const canAsk = modeControl.view().canAsk && !state.busy;
    els.modeRemote.disabled = state.busy;
    els.modeLocal.disabled = state.busy;
    els.questionInput.disabled = state.busy;
    els.togglePassages.disabled = state.busy;
    els.submitBtn.disabled = !canAsk;
    els.examplesList.querySelectorAll("button").forEach((btn) => {
      btn.disabled = !canAsk;
    });
  }

  // A wrong setting in .env: nothing works before it is corrected, the home page stays hidden.
  function isLocked() {
    const { error } = modeControl.view();
    return Boolean(error) && error.kind === "config_error";
  }

  function renderMode(view) {
    const isRemote = view.mode === "remote";
    els.modeRemote.setAttribute("aria-pressed", String(isRemote));
    els.modeLocal.setAttribute("aria-pressed", String(!isRemote));
    els.homeModeTag.textContent = isRemote
      ? "Mode en ligne recommandé"
      : "Démo hors ligne : réponses peu fiables";
    els.modeCaption.textContent = isRemote
      ? "Recommandé. La question part sur Internet."
      : "Démo hors ligne : réponses peu fiables.";

    if (view.phase === "ready") {
      hideBanner();
      state.statusData = view.status;
      renderStatus(view.status);
      if (els.viewHome.hidden && els.viewWait.hidden && els.viewResult.hidden) showView("home");
    } else {
      const checking = view.phase === "checking";
      els.homePrivacy.textContent = checking
        ? "Vérification du mode choisi : aucune question ne peut partir avant la fin."
        : "Mode non vérifié : aucune question ne peut partir.";
      els.homeWaitHint.textContent = checking ? "Vérification en cours…" : "Mode non vérifié";
      els.statusPillText.textContent = checking ? "Vérification…" : "À vérifier";
      els.statusDot.classList.add("is-warn");
      if (!checking) renderModeFailure(view.error);
    }
    refreshControls();
  }

  function renderModeFailure(error) {
    if (error && error.kind === "config_error") {
      showView("none"); // also hides the floating dock and the citation popover
      showBanner(error.title, error.message, { lockPage: true, offerRetry: true });
      return;
    }
    showBanner(
      (error && error.title) || "Le serveur local ne répond plus",
      (error && error.message) || "Vérifiez que scripts/app.py est toujours lancé dans votre terminal, puis réessayez.",
      { offerRetry: true }
    );
  }

  function renderStatus(data) {
    els.modeRemote.textContent = data.remote_label;
    els.modeLocal.textContent = data.local_label;
    els.homeWaitHint.textContent = data.usual_wait;
    els.homePrivacy.textContent = data.notice;
    els.homeReliability.textContent = data.caution;
    els.waitPrivacy.textContent = data.notice;
    els.waitUsual.textContent = data.usual_wait;
    document.querySelectorAll("[data-search-place]").forEach((place) => { place.textContent = data.search_place; });
    if (!data.remote && data.ollama_elsewhere) { // not offline: the question goes to the other computer
      els.homeModeTag.textContent = "Démo : réponses peu fiables";
      els.modeCaption.textContent = "Démo : réponses peu fiables. La question part vers un autre ordinateur.";
    }
    els.homeChunkCount.textContent = data.chunk_count
      ? `${data.chunk_count} passages`
      : "Index à préparer";
    els.questionInput.maxLength = data.max_question_chars || 600;
    updateCharCounter();
    els.reliabilityText.textContent = data.reliability;

    els.regGrid.replaceChildren();
    data.regulations.forEach((regulation) => {
      const tile = el("div", "reg-tile");
      tile.append(el("h3", "", regulation.name), el("p", "", regulation.detail));
      els.regGrid.appendChild(tile);
    });

    els.readinessList.replaceChildren();
    let allOk = true;
    (data.states || []).forEach((item) => {
      const li = el("li", item.ok ? "" : "is-off", item.label);
      els.readinessList.appendChild(li);
      if (!item.ok) allOk = false;
    });
    els.statusDot.classList.toggle("is-warn", !allOk);
    els.statusPillText.textContent = allOk ? "État et fiabilité" : "À vérifier";

    els.examplesList.replaceChildren();
    (data.examples || []).forEach((example) => {
      const li = el("li");
      const btn = el("button", "example-item-btn", frenchPunct(example));
      btn.type = "button";
      btn.addEventListener("click", () => {
        els.questionInput.value = example;
        updateCharCounter();
        submitQuestion(example);
      });
      li.appendChild(btn);
      els.examplesList.appendChild(li);
    });
  }

  function switchMode(newMode) {
    const view = modeControl.view();
    if (state.busy || (view.mode === newMode && view.phase !== "failed")) return;
    modeControl.select(newMode);
  }

  /* ------------------------------------------------------------
   * Wait: the steps of the chosen mode (from the server), with an estimate of the current one
   * ------------------------------------------------------------ */
  function startWait(question) {
    els.waitQuestion.textContent = frenchPunct(question);
    renderWaitSteps();
    state.waitStartMs = Date.now();
    updateWaitProgress(0);
    showView("wait");
    stopWaitTimer();
    state.waitTimerId = window.setInterval(() => {
      const elapsed = Math.floor((Date.now() - state.waitStartMs) / 1000);
      updateWaitProgress(elapsed);
    }, 500);
  }

  function stopWaitTimer() {
    if (state.waitTimerId !== null) {
      window.clearInterval(state.waitTimerId);
      state.waitTimerId = null;
    }
  }

  function renderWaitSteps() {
    els.waitTimeline.replaceChildren();
    state.statusData.steps.forEach((step) => {
      const li = el("li", "is-todo");
      const row = el("div", "tl-row");
      row.append(el("strong", "", step.title), el("span", "", step.usual));
      li.append(row, el("p", "", step.detail));
      els.waitTimeline.appendChild(li);
    });
  }

  // The server gives no news while it works: the current step is an estimate from the usual times, and says so. The last
  // step (the checks) is never announced: only the answer proves that it is over.
  function updateWaitProgress(sec) {
    const steps = state.statusData.steps;
    const total = steps.reduce((sum, step) => sum + step.seconds, 0);
    const pct = Math.min(94, Math.max(8, Math.round((sec / total) * 92)));
    els.waitElapsed.textContent = `${sec} s écoulées`;
    els.waitProgressbar.setAttribute("aria-valuenow", String(pct));
    els.waitProgressFill.style.width = `${pct}%`;

    let active = 0;
    let end = steps[0].seconds;
    while (active < steps.length - 2 && sec >= end) {
      active += 1;
      end += steps[active].seconds;
    }
    const label = `Étape probable, ${active + 1} sur ${steps.length} : ${steps[active].title}`;
    if (els.waitStageLabel.textContent !== label) els.waitStageLabel.textContent = label; // read aloud at each change only
    els.waitTimeline.querySelectorAll("li").forEach((li, idx) => {
      li.classList.toggle("is-done", idx < active);
      li.classList.toggle("is-now", idx === active);
      li.classList.toggle("is-todo", idx > active);
    });
  }

  /* ------------------------------------------------------------
   * Ask question
   * ------------------------------------------------------------ */
  async function submitQuestion(rawQuestion) {
    const { mode, canAsk } = modeControl.view();
    if (state.busy || !canAsk) return; // nothing leaves before the mode shown is confirmed
    const question = rawQuestion.trim();
    if (!question) {
      showBanner("Écrivez d'abord une question", "Écrivez d'abord une question.");
      els.questionInput.focus();
      return;
    }
    hideBanner();
    closeStatusPopover();
    state.lastQuestion = question;
    setBusy(true);
    startWait(question);

    try {
      const res = await fetch("/api/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({ question, mode }),
      });
      const data = await res.json();
      stopWaitTimer();
      setBusy(false);

      if (data.kind === "personal_data_refusal") {
        showView("home");
        showBanner(data.title, data.message, { offerLocal: true });
        return;
      }
      if (data.kind === "error") {
        showView("home");
        showBanner(data.title, data.message, { offerLocal: Boolean(data.offer_local) });
        return;
      }
      if (data.kind === "answer") {
        state.currentResult = data;
        renderResult(data);
        showView("result");
        return;
      }
      showView("home");
      showBanner("Le copilote n'a pas pu répondre", "Réponse inattendue du serveur local.");
    } catch (_err) {
      stopWaitTimer();
      setBusy(false);
      showView("home");
      showBanner(
        "Le serveur local ne répond plus",
        "Vérifiez que scripts/app.py est toujours lancé dans votre terminal."
      );
    }
  }

  /* ------------------------------------------------------------
   * Render Result (Answer OR Refusal + Floating Law Inspector)
   * ------------------------------------------------------------ */
  function renderResult(data) {
    els.resultQuestion.textContent = frenchPunct(data.question);
    els.resultDisclaimer.textContent = data.disclaimer;
    els.resultMeta.textContent = `${data.signature} ${data.times}`;

    els.resultCaution.textContent = data.caution;

    const isRefusal = Boolean(data.refusal);
    els.resultSheetLabel.textContent = isRefusal ? "Aucune réponse affichée" : "Réponse du copilote";

    // Summary capsule
    els.summaryItems.replaceChildren();
    if (isRefusal) {
      els.summaryCapsule.hidden = true;
      els.refusalBox.hidden = false;
      els.refusalTitle.textContent = data.refusal.title;
      els.refusalExplanation.textContent = data.refusal.explanation;
      els.answerProse.replaceChildren();
      els.answerProse.hidden = true;
    } else {
      els.summaryCapsule.hidden = false;
      els.refusalBox.hidden = true;
      els.answerProse.hidden = false;

      const s = data.stats;
      const regs = s.regulations.length ? ` (${s.regulations.join(" et ")})` : "";
      const artSpan = el("span");
      const artStrong = el("strong", "", s.cited_label);
      artSpan.append(artStrong, regs);
      els.summaryItems.appendChild(artSpan);

      const exSpan = el("span");
      const exStrong = el("strong", "", `${s.extract_count} ${s.extract_count > 1 ? "extraits vérifiés" : "extrait vérifié"}`);
      exSpan.append(exStrong);
      els.summaryItems.appendChild(exSpan);

      if (s.warning_count > 0) {
        const alertBtn = el(
          "button",
          "summary-alert-link",
          s.warning_count === 1 ? "1 point à vérifier" : `${s.warning_count} points à vérifier`
        );
        alertBtn.type = "button";
        alertBtn.addEventListener("click", () => {
          els.alertsCard.scrollIntoView({ behavior: "smooth", block: "center" });
        });
        els.summaryItems.appendChild(alertBtn);
      }

      // Server-sanitized HTML from compliance_copilot.web.answer_html
      els.answerProse.innerHTML = data.answer_html;
      bindAnswerCitations();
    }

    // Alerts
    els.alertsList.replaceChildren();
    if (data.warnings && data.warnings.length > 0) {
      els.alertsCard.hidden = false;
      els.alertsTitle.textContent =
        data.warnings.length === 1 ? "Un point à vérifier" : `${data.warnings.length} points à vérifier`;
      data.warnings.forEach((warning) => {
        els.alertsList.appendChild(el("li", "", warning));
      });
    } else {
      els.alertsCard.hidden = true;
    }

    // Fixed notes (server-sanitized HTML from compliance_copilot.web.linked)
    els.notesStack.replaceChildren();
    if (data.notes && data.notes.length > 0) {
      els.notesStack.hidden = false;
      data.notes.forEach((note) => {
        const p = el("p", "note-item");
        p.innerHTML = note.html;
        els.notesStack.appendChild(p);
      });
    } else {
      els.notesStack.hidden = true;
    }

    // Uncited articles
    els.othersList.replaceChildren();
    if (!isRefusal && data.others && data.others.length > 0) {
      els.othersDrawer.hidden = false;
      els.othersDrawer.open = false;
      els.othersSummary.textContent = `Autres articles lus, non cités (${data.others.length})`;
      data.others.forEach((item) => {
        const li = el("li");
        li.appendChild(safeLink(item.url, item.place));
        li.appendChild(el("span", "", item.title));
        els.othersList.appendChild(li);
      });
    } else {
      els.othersDrawer.hidden = true;
    }

    // Passages given to model (toggled on demand without re-asking)
    renderPassages(data);

    // Floating Law Inspector (Right plane)
    renderInspector(data);

    // Floating bottom dock
    renderBottomDock(data);
  }

  function renderPassages(data) {
    els.passagesList.replaceChildren();
    if (!data || !data.passages || data.passages.length === 0 || !state.showPassages) {
      els.passagesDrawer.hidden = true;
      return;
    }
    els.passagesDrawer.hidden = false;
    els.passagesDrawer.open = true;
    els.passagesSummary.textContent = `Passages donnés au modèle (${data.passages.length})`;
    data.passages.forEach((p) => {
      const details = el("details", "passage-item");
      details.appendChild(el("summary", "", `${p.number}. ${p.place}`));
      (p.paragraphs || []).forEach((line) => {
        details.appendChild(el("p", "", line));
      });
      els.passagesList.appendChild(details);
    });
  }

  /* ------------------------------------------------------------
   * Floating Law Inspector: Tabbed per article + "Tous" view
   * ------------------------------------------------------------ */
  function renderInspector(data) {
    const isRefusal = Boolean(data.refusal);
    els.inspectorTabs.replaceChildren();
    els.inspectorBody.replaceChildren();

    if (isRefusal) {
      state.lawOpen = true;
      els.resultStage.classList.remove("law-collapsed");
      els.inspectorTitle.textContent = "Articles consultés";
      els.inspectorSub.textContent = `${data.others.length} passages lus, 0 extrait retenu`;
      els.inspectorTabs.hidden = true;
      els.inspectorFoot.hidden = true;
      els.btnCloseLaw.hidden = true;

      const info = el("div", "zero-proof-box");
      info.appendChild(el("strong", "", "Aucune phrase officielle retenue"));
      info.appendChild(
        el(
          "span",
          "",
          "Ces articles étaient les plus proches dans le corpus, mais aucun ne permet de répondre directement. Vous pouvez les ouvrir sur EUR-Lex."
        )
      );
      els.inspectorBody.appendChild(info);

      (data.others || []).forEach((src) => {
        els.inspectorBody.appendChild(buildSourceCard(src, true));
      });
      return;
    }

    const sources = data.sources || [];
    els.btnCloseLaw.hidden = false;

    if (sources.length === 0) {
      setLawOpen(false);
      els.btnToggleLaw.hidden = true;
      return;
    }

    els.btnToggleLaw.hidden = false;
    els.inspectorTitle.textContent = "Ce que dit la loi";
    els.inspectorSub.textContent = "Extraits vérifiés mot pour mot";
    els.inspectorTabs.hidden = false;

    // Build tabs in reading order of appearance in the answer so line 1 matches tab 1
    const firstOrder = [];
    els.answerProse.querySelectorAll(".cc-ref").forEach((ref) => {
      const n = Number(ref.dataset.source || ref.textContent.trim());
      if (!firstOrder.includes(n)) firstOrder.push(n);
    });
    const orderedSources = [...sources].sort((a, b) => {
      const ia = firstOrder.indexOf(a.number);
      const ib = firstOrder.indexOf(b.number);
      return (ia === -1 ? 999 : ia) - (ib === -1 ? 999 : ib);
    });
    state.currentResult.sources = orderedSources;

    orderedSources.forEach((src) => {
      const tab = el("button", "inspector-tab", `[${src.number}] ${src.short_label}`);
      tab.type = "button";
      tab.setAttribute("role", "tab");
      tab.dataset.tabSource = String(src.number);
      tab.id = `tab-${src.number}`;
      tab.setAttribute("aria-controls", "inspector-body");
      tab.addEventListener("click", () => selectSource(src.number, true));
      els.inspectorTabs.appendChild(tab);
    });

    if (orderedSources.length > 1) {
      const allTab = el("button", "inspector-tab", `Tous (${orderedSources.length})`);
      allTab.type = "button";
      allTab.setAttribute("role", "tab");
      allTab.dataset.tabSource = "all";
      allTab.id = "tab-all";
      allTab.setAttribute("aria-controls", "inspector-body");
      allTab.addEventListener("click", () => selectSource("all", false));
      els.inspectorTabs.appendChild(allTab);
    }

    setLawOpen(true);
    selectSource(orderedSources[0].number, false);
  }

  function buildSourceCard(src, muted) {
    const section = el("section", "source-panel");
    section.id = `source-${src.number}`;
    section.dataset.sourceCard = String(src.number);

    const head = el("div", "source-panel-head");
    head.appendChild(el("span", muted ? "source-badge is-muted" : "source-badge", String(src.number)));
    head.appendChild(el("h3", "", src.place));
    section.appendChild(head);

    section.appendChild(el("p", "source-panel-title", src.title));

    if (!muted) {
      const extracts = src.extracts || [];
      if (extracts.length === 0) {
        section.appendChild(
          el("p", "law-none", "Aucune phrase de ce passage n'a été recopiée : lisez l'article pour vérifier.")
        );
      } else {
        extracts.forEach((ex) => {
          if (ex.folded) {
            const details = el("details", "law-quote-fold");
            const summary = el("summary");
            summary.appendChild(el("span", "fold-preview", `« ${ex.preview} […] »`));
            summary.appendChild(el("span", "fold-cta fold-open", `Lire l'extrait entier (${ex.word_count} mots)`));
            summary.appendChild(el("span", "fold-cta fold-close", "Replier l'extrait"));
            details.appendChild(summary);
            details.appendChild(el("blockquote", "law-quote", `« ${ex.text} »`));
            section.appendChild(details);
          } else {
            section.appendChild(el("blockquote", "law-quote", `« ${ex.text} »`));
          }
        });
      }
    }

    const linkLine = el("p", "source-eurlex");
    linkLine.appendChild(safeLink(src.url, src.link_label || "Lire l'article sur EUR-Lex"));
    if (src.version_date) {
      linkLine.appendChild(el("span", "", `version du ${src.version_date}`));
    }
    section.appendChild(linkLine);
    return section;
  }

  function selectSource(target, pulse) {
    if (!state.currentResult || !state.currentResult.sources) return;
    const sources = state.currentResult.sources;
    state.activeSource = target;

    if (!state.lawOpen) {
      setLawOpen(true);
    }

    // Update tabs
    els.inspectorTabs.querySelectorAll(".inspector-tab").forEach((tab) => {
      const selected = tab.dataset.tabSource === String(target);
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1; // Tab enters the list once, then the arrows move inside it
    });
    els.inspectorBody.setAttribute("aria-labelledby", `tab-${target}`);
    els.inspectorBody.scrollTop = 0;

    // Render body
    els.inspectorBody.replaceChildren();
    if (target === "all") {
      sources.forEach((src) => {
        els.inspectorBody.appendChild(buildSourceCard(src, false));
      });
      els.inspectorFoot.hidden = true;
    } else {
      const idx = sources.findIndex((s) => s.number === Number(target));
      const chosen = idx >= 0 ? sources[idx] : sources[0];
      if (chosen) {
        els.inspectorBody.appendChild(buildSourceCard(chosen, false));
      }
      if (sources.length > 1 && idx >= 0) {
        els.inspectorFoot.hidden = false;
        els.inspectorCounter.textContent = `${idx + 1} / ${sources.length}`;
        els.btnPrevSource.disabled = idx === 0;
        els.btnNextSource.disabled = idx === sources.length - 1;
      } else {
        els.inspectorFoot.hidden = true;
      }
    }

    // Bidirectional highlight in Answer Prose & Bottom Dock
    els.answerProse.querySelectorAll(".cc-ref").forEach((ref) => {
      ref.classList.toggle("is-active", target !== "all" && ref.dataset.source === String(target));
    });
    els.answerProse.querySelectorAll("p, li").forEach((block) => {
      const hasMatch =
        target !== "all" &&
        Boolean(block.querySelector(`.cc-ref[data-source="${String(target)}"]`));
      block.classList.toggle("is-linked", hasMatch);
    });
    els.bottomDockSources.querySelectorAll(".bottom-dock-btn").forEach((btn) => {
      btn.classList.toggle("is-active", btn.dataset.dockSource === String(target));
    });

    if (pulse) {
      els.lawInspector.classList.remove("is-pulsing");
      void els.lawInspector.offsetWidth;
      els.lawInspector.classList.add("is-pulsing");
      window.setTimeout(() => els.lawInspector.classList.remove("is-pulsing"), 420);
      if (window.innerWidth <= 980) {
        els.lawInspector.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }
  }

  function setLawOpen(open) {
    state.lawOpen = open;
    els.resultStage.classList.toggle("law-collapsed", !open);
    els.btnToggleLaw.setAttribute("aria-expanded", String(open));
    els.btnToggleLaw.textContent = open ? "Masquer la loi" : "Afficher la loi";
    els.bottomDockLaw.textContent = open ? "Masquer la loi" : "Afficher la loi";
    updateBottomDockVisibility();
  }

  /* ------------------------------------------------------------
   * Bidirectional citations + Floating hover/focus proof popover
   * ------------------------------------------------------------ */
  function bindAnswerCitations() {
    els.answerProse.querySelectorAll(".cc-ref").forEach((ref) => {
      const num = Number(ref.dataset.source || ref.textContent.trim());
      ref.dataset.source = String(num);
      ref.addEventListener("click", (ev) => {
        ev.preventDefault();
        hideCitePopover();
        selectSource(num, true);
      });
      ref.addEventListener("mouseenter", () => showCitePopover(ref, num));
      ref.addEventListener("mouseleave", hideCitePopover);
      ref.addEventListener("focus", () => showCitePopover(ref, num));
      ref.addEventListener("blur", hideCitePopover);
    });
  }

  function showCitePopover(anchor, num) {
    if (!state.currentResult || window.innerWidth <= 980) return;
    const src = (state.currentResult.sources || []).find((s) => s.number === num);
    if (!src) return;

    els.popoverPlace.textContent = `[${src.number}] ${src.place}`;
    els.popoverTitle.textContent = src.title;
    const first = src.extracts && src.extracts[0];
    if (first) {
      const snippet = first.text.length > 200 ? `${first.text.slice(0, 200).trim()}…` : first.text;
      els.popoverQuote.textContent = `« ${snippet} »`;
      els.popoverQuote.hidden = false;
    } else {
      els.popoverQuote.hidden = true;
    }

    els.citePopover.hidden = false;
    const rect = anchor.getBoundingClientRect();
    const popRect = els.citePopover.getBoundingClientRect();
    let top = rect.top - popRect.height - 10;
    if (top < 84) top = rect.bottom + 10;
    let left = rect.left - popRect.width / 2 + rect.width / 2;
    left = Math.max(12, Math.min(window.innerWidth - popRect.width - 12, left));
    els.citePopover.style.top = `${Math.round(top)}px`;
    els.citePopover.style.left = `${Math.round(left)}px`;
  }

  function hideCitePopover() {
    els.citePopover.hidden = true;
  }

  /* ------------------------------------------------------------
   * Floating bottom dock for quick jumps on long answers
   * ------------------------------------------------------------ */
  function renderBottomDock(data) {
    if (data.refusal || !data.sources || data.sources.length === 0) {
      els.bottomDock.hidden = true;
      document.body.classList.remove("dock-visible");
      return;
    }
    els.bottomDockSources.replaceChildren();
    data.sources.forEach((src) => {
      const btn = el("button", "bottom-dock-btn", `[${src.number}] ${src.short_label}`);
      btn.type = "button";
      btn.dataset.dockSource = String(src.number);
      if (state.activeSource === src.number) btn.classList.add("is-active");
      btn.addEventListener("click", () => selectSource(src.number, true));
      els.bottomDockSources.appendChild(btn);
    });

    if (data.warnings && data.warnings.length > 0) {
      els.bottomDockAlert.hidden = false;
      els.bottomDockAlert.textContent =
        data.warnings.length === 1 ? "1 alerte" : `${data.warnings.length} alertes`;
    } else {
      els.bottomDockAlert.hidden = true;
    }
    updateBottomDockVisibility();
  }

  function updateBottomDockVisibility() {
    const hasSources =
      !els.viewResult.hidden &&
      state.currentResult &&
      !state.currentResult.refusal &&
      state.currentResult.sources &&
      state.currentResult.sources.length > 0;
    const shouldShow = Boolean(hasSources && (!state.lawOpen || window.scrollY > 140));
    els.bottomDock.hidden = !shouldShow;
    document.body.classList.toggle("dock-visible", shouldShow);
  }

  window.addEventListener("scroll", () => {
    updateBottomDockVisibility();
    hideCitePopover(); // it is placed on the screen, not in the text
  }, { passive: true });

  /* ------------------------------------------------------------
   * Status popover helpers & events
   * ------------------------------------------------------------ */
  function toggleStatusPopover() {
    const open = els.statusPopover.hidden;
    els.statusPopover.hidden = !open;
    els.statusToggle.setAttribute("aria-expanded", String(open));
  }

  function closeStatusPopover() {
    els.statusPopover.hidden = true;
    els.statusToggle.setAttribute("aria-expanded", "false");
  }

  els.brandHome.addEventListener("click", (ev) => {
    ev.preventDefault();
    if (!state.busy && !isLocked()) showView("home");
  });
  els.modeRemote.addEventListener("click", () => switchMode("remote"));
  els.modeLocal.addEventListener("click", () => switchMode("local"));
  els.statusToggle.addEventListener("click", toggleStatusPopover);

  els.togglePassages.addEventListener("change", () => {
    state.showPassages = els.togglePassages.checked;
    if (state.currentResult) {
      renderPassages(state.currentResult);
    }
  });

  els.questionInput.addEventListener("input", updateCharCounter);
  els.questionInput.addEventListener("keydown", (ev) => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key === "Enter") {
      ev.preventDefault();
      submitQuestion(els.questionInput.value);
    }
  });

  els.askForm.addEventListener("submit", (ev) => {
    ev.preventDefault();
    submitQuestion(els.questionInput.value);
  });

  els.btnNewQuestion.addEventListener("click", () => {
    els.questionInput.value = "";
    updateCharCounter();
    showView("home");
    els.questionInput.focus();
  });

  els.btnRephrase.addEventListener("click", () => {
    els.questionInput.value = state.lastQuestion;
    updateCharCounter();
    showView("home");
    els.questionInput.focus();
  });

  els.btnToggleLaw.addEventListener("click", () => setLawOpen(!state.lawOpen));
  els.btnCloseLaw.addEventListener("click", () => setLawOpen(false));
  els.bottomDockLaw.addEventListener("click", () => setLawOpen(!state.lawOpen));
  els.bottomDockAlert.addEventListener("click", () => {
    els.alertsCard.scrollIntoView({ behavior: "smooth", block: "center" });
  });
  els.bottomDockTop.addEventListener("click", () => {
    els.questionInput.value = "";
    updateCharCounter();
    showView("home");
    els.questionInput.focus();
  });

  els.inspectorTabs.addEventListener("keydown", (ev) => {
    const tabs = [...els.inspectorTabs.querySelectorAll(".inspector-tab")];
    const at = tabs.indexOf(document.activeElement);
    const next = { ArrowRight: at + 1, ArrowLeft: at - 1, Home: 0, End: tabs.length - 1 }[ev.key];
    if (at < 0 || next === undefined) return;
    ev.preventDefault();
    const tab = tabs[(next + tabs.length) % tabs.length];
    const source = tab.dataset.tabSource;
    selectSource(source === "all" ? "all" : Number(source), false);
    tab.focus();
  });

  els.btnPrevSource.addEventListener("click", () => {
    if (!state.currentResult) return;
    const sources = state.currentResult.sources || [];
    const idx = sources.findIndex((s) => s.number === Number(state.activeSource));
    if (idx > 0) selectSource(sources[idx - 1].number, true);
  });

  els.btnNextSource.addEventListener("click", () => {
    if (!state.currentResult) return;
    const sources = state.currentResult.sources || [];
    const idx = sources.findIndex((s) => s.number === Number(state.activeSource));
    if (idx >= 0 && idx < sources.length - 1) selectSource(sources[idx + 1].number, true);
  });

  document.addEventListener("keydown", (ev) => {
    if (ev.key === "Escape") {
      closeStatusPopover();
      hideCitePopover();
    }
  });

  document.addEventListener("click", (ev) => {
    if (
      !els.statusPopover.hidden &&
      !els.statusPopover.contains(ev.target) &&
      !els.statusToggle.contains(ev.target)
    ) {
      closeStatusPopover();
    }
  });

  // Boot
  modeControl.select("remote");
})();
