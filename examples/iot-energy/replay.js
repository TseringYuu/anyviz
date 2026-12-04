/* Deterministic replay model; no wall clock, networking or DOM. */
(() => {
  'use strict';
  const order = { critical: 2, warning: 1 };
  function start() {
    return { cursor: 0, snapshot: null, history: [], recoveredAt: null, intake: 'none' };
  }
  function advance(previous, cursor, source, maxAge) {
    if (!Number.isSafeInteger(cursor) || cursor < previous.cursor) throw new RangeError('Replay cursor cannot move backward; restart and seek instead.');
    const state = { ...previous, cursor, intake: 'none' };
    if (!source) return state;
    if (!Number.isSafeInteger(source.second) || source.second < 0 || source.second > cursor) throw new RangeError('Invalid observation timestamp.');
    const last = previous.snapshot?.second ?? -1;
    if (source.second <= last) {
      state.intake = source.second === last ? 'duplicate' : 'out-of-order';
      return state;
    }
    state.intake = 'accepted';
    state.snapshot = source;
    state.history = [...previous.history, source];
    state.recoveredAt = last >= 0 && cursor - last > maxAge && cursor - source.second <= maxAge ? source.second : previous.recoveredAt;
    return state;
  }
  function seek(fixture, target) {
    if (!Number.isSafeInteger(target) || target < 0 || target > fixture.duration) throw new RangeError('Outside replay range.');
    let state = start();
    for (let cursor = 0; cursor < target; cursor += fixture.interval) state = advance(state, cursor, fixture.packets[cursor], fixture.staleAfter);
    return advance(state, target, fixture.packets[target], fixture.staleAfter);
  }
  function describe(state, maxAge) {
    const { snapshot, cursor, history, recoveredAt, intake } = state;
    const age = snapshot ? cursor - snapshot.second : null;
    const freshness = !snapshot ? 'empty' : age > maxAge ? 'stale' : 'fresh';
    const alertsKnown = Array.isArray(snapshot?.active);
    const alerts = [...(alertsKnown ? snapshot.active : [])].sort((a, b) => order[b.severity] - order[a.severity] || a.openedAt - b.openedAt || a.id.localeCompare(b.id));
    return { snapshot, cursor, history, intake, age, freshness, alertsKnown, alerts, highest: alerts[0] ?? null, recoveredAt };
  }
  const api = { start, advance, seek, describe };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else window.AnyVizEnergyReplay = api;
})();
