'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fixture = require('./fixture.js');
const { start, advance, seek, describe } = require('./replay.js');
const at = second => describe(seek(fixture, second), fixture.staleAfter);

test('no data is distinct from a measured zero alert count', () => {
  assert.equal(at(0).freshness, 'empty');
  assert.equal(at(0).snapshot, null);
  assert.equal(at(10).freshness, 'fresh');
  assert.equal(at(10).alerts.length, 0);
});
test('all alert views are driven by the accepted snapshot', () => {
  const reading = at(20);
  assert.equal(reading.snapshot.second, 20);
  assert.equal(reading.snapshot.temperature, 104);
  assert.equal(reading.alerts.length, 2);
  assert.equal(reading.highest.severity, 'critical');
  assert.equal(reading.highest.asset, fixture.transformer);
  assert.equal(reading.highest.value, reading.snapshot.temperature);
  assert.deepEqual(reading.alerts.map(x => x.id), ['AL-042', 'AL-018']);
});
test('duplicate and out-of-order packets do not alter accepted observations or freshness', () => {
  assert.equal(at(30).intake, 'duplicate');
  assert.equal(at(40).intake, 'out-of-order');
  for (const t of [30, 40, 50]) {
    assert.equal(at(t).snapshot, at(20).snapshot);
    assert.equal(at(t).age, t - 20);
    assert.deepEqual(at(t).history.map(s => s.second), [10, 20]);
  }
});
test('exact expiry boundary is explicit and stale data retain the last known critical incident', () => {
  assert.equal(at(40).freshness, 'fresh');
  assert.equal(at(41).freshness, 'stale');
  assert.equal(at(50).freshness, 'stale');
  assert.equal(at(50).highest.id, 'AL-042');
  assert.equal(at(50).snapshot.temperature, 104);
});
test('even a newer delayed timestamp cannot falsely declare recovery', () => {
  const next = advance(seek(fixture, 50), 60, { ...fixture.packets[20], second: 25 }, fixture.staleAfter);
  const reading = describe(next, fixture.staleAfter);
  assert.equal(reading.freshness, 'stale');
  assert.equal(reading.recoveredAt, null);
  assert.equal(reading.snapshot.second, 25);
});
test('real checkpoint recovery accepts a new source timestamp and synchronizes severity and count', () => {
  assert.equal(at(60).freshness, 'fresh');
  assert.equal(at(60).snapshot.second, 60);
  assert.equal(at(60).recoveredAt, 60);
  assert.equal(at(60).alerts.length, 1);
  assert.equal(at(60).highest.severity, 'warning');
  assert.equal(at(80).alerts.length, 0);
  assert.equal(at(80).highest, null);
});
test('seeking and playing produce identical state; the reducer never moves time backward', () => {
  let state = start();
  for (let t = 0; t <= 80; t += 10) {
    state = advance(state, t, fixture.packets[t], fixture.staleAfter);
    assert.deepEqual(state, seek(fixture, t));
  }
  assert.throws(() => advance(state, 10, null, 20), /backward/);
  assert.throws(() => advance(start(), 0, {second: 10}, 20), /timestamp/);
});
test('a late critical packet cannot relive a superseded incident', () => {
  const clean = seek(fixture, 70);
  const late = advance(clean, 75, fixture.packets[20], fixture.staleAfter);
  const view = describe(late, fixture.staleAfter);
  assert.equal(view.intake, 'out-of-order');
  assert.equal(view.snapshot.second, 70);
  assert.equal(view.highest, null);
  assert.equal(view.alertsKnown, true);
  assert.equal(view.alerts.length, 0);
});
test('partial telemetry may be fresh while its values or alert register remain unknown', () => {
  const packet = { second: 10, temperature: null, load: null, online: null, total: null, active: null };
  const view = describe(advance(start(), 10, packet, fixture.staleAfter), fixture.staleAfter);
  assert.equal(view.freshness, 'fresh');
  assert.equal(view.snapshot.temperature, null);
  assert.equal(view.alertsKnown, false);
  assert.equal(view.highest, null);
});
