"""Where a question may go: the same rules for the remote API, for Ollama and for the embeddings."""

import functools
import ipaddress
import urllib.parse
import urllib.request


def on_this_computer(url: str) -> bool:
    """True when the address is this computer itself (localhost, 127.x.x.x, ::1): what is sent there does not leave it."""
    host = (urllib.parse.urlparse(url).hostname or "").rstrip(".")
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return host == "localhost" or host.endswith(".localhost")


def web_address(url: str) -> bool:
    """True for http://… and https://… with a host: never a file (file://localhost/…) or another protocol."""
    parts = urllib.parse.urlparse(url)
    return parts.scheme in ("http", "https") and bool(parts.hostname)


def safe_for_a_key(url: str) -> bool:
    """True when a key may be sent there: https, or http without leaving this computer."""
    return web_address(url) and (urllib.parse.urlparse(url).scheme == "https" or on_this_computer(url))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """An answer that sends elsewhere is an error (HTTPError 3xx): the other address is never called."""

    def redirect_request(self, *args, **kwargs) -> None:
        return None


@functools.cache
def _opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(NoRedirect)


def open_url(request: urllib.request.Request, timeout: float):
    """urllib.request.urlopen, without following any redirection."""
    return _opener().open(request, timeout=timeout)
