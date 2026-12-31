/* Which mode the page uses, and whether a question may leave: one source of truth, without any DOM (tests/test_mode_js.py).
 *
 * The mode shown and the mode used must never differ: « Rien ne sort de votre ordinateur » would then be false. So the mode
 * changes at once on a click, no question can be asked until the server has confirmed it, an answer that comes too late is
 * ignored, and after a failure nothing can be asked before a new check.
 */
(function (root) {
  "use strict";

  /** fetchStatus(mode) → the status of /api/status; onChange(view) is called each time something changes. */
  function createModeControl({ fetchStatus, onChange, initial }) {
    let mode = initial;
    let phase = "checking"; // "checking" | "ready" | "failed"
    let status = null; // answer of the server: only when ready
    let error = null; // answer of the server after a failure, null when it did not answer
    let ticket = 0;

    const view = () => ({ mode, phase, status, error, canAsk: phase === "ready" });

    async function select(next) {
      const mine = ++ticket;
      [mode, phase, status, error] = [next, "checking", null, null];
      onChange(view());
      let data = null;
      try {
        data = await fetchStatus(next);
      } catch (_err) {
        data = null;
      }
      if (mine !== ticket) return; // another choice was made meanwhile
      const confirmed = Boolean(data) && data.kind === "status" && data.mode === next;
      [phase, status, error] = confirmed ? ["ready", data, null] : ["failed", null, data];
      onChange(view());
    }

    return { select, view };
  }

  if (typeof module !== "undefined" && module.exports) module.exports = { createModeControl };
  else root.createModeControl = createModeControl;
})(typeof window === "undefined" ? globalThis : window);
