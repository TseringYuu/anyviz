/* Browser compositor. Every displayed measure derives from one describe() result. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const fixture = window.AnyVizEnergyFixture;
  const model = window.AnyVizEnergyReplay;
  if (!fixture || !model) { $('load-error').hidden = false; return; }
  const ns = 'http://www.w3.org/2000/svg';
  const base = Date.parse(fixture.base);
  const date = new Intl.DateTimeFormat('en-GB', { year:'numeric', month:'short', day:'numeric', timeZone:'UTC' });
  const time = second => new Date(base + second * 1000).toISOString().slice(11, 19) + ' UTC';
  const valid = Number.isFinite;
  const text = (id, value) => { $(id).textContent = value; };
  text('source-date', date.format(base) + ' · All times UTC');
  let state = model.seek(fixture, fixture.initial);
  let played = false;
  let timer = null;
  let announcement = '';
  const checkpoints = fixture.points.map(point => {
    const button = document.createElement('button');
    const stamp = document.createElement('span');
    button.className = 'checkpoint';
    button.type = 'button';
    stamp.textContent = time(point.second).slice(0, 8);
    button.append(stamp, point.label);
    button.addEventListener('click', () => {
      pause(); state = model.seek(fixture, point.second); render();
    });
    $('checkpoints').append(button);
    return { point, button };
  });
  function svg(name, attrs, label) {
    const node = document.createElementNS(ns, name);
    Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, value));
    if (label !== undefined) node.textContent = label;
    return node;
  }
  function trend(read) {
    const max = fixture.duration;
    const x = second => 34 + second / max * 596;
    const y = temperature => 142 - (temperature - 80) / 30 * 118;
    const grid = '#536158', pale = '#b9c6bc', amber = '#f4cd87', mint = '#d4eab8';
    const observed = read.history.filter(item => valid(item.temperature));
    text('trace-desc', observed.length ? read.history.map(item => time(item.second) + ', ' + (valid(item.temperature) ? item.temperature + ' degrees Celsius' : 'temperature unavailable')).join('; ') + (read.freshness === 'stale' ? '; latest observed value retained, no newer data' : '') : 'No temperature observation has arrived.');
    const group = svg('g', { 'aria-hidden': 'true' });
    for (const deg of [80, 95, 110]) {
      group.append(svg('line', { x1:34, x2:630, y1:y(deg), y2:y(deg), stroke:deg === 95 ? amber : grid, 'stroke-dasharray':deg === 95 ? '7 6' : '0' }));
      group.append(svg('text', { x:3, y:y(deg)+4, fill:deg === 95 ? amber : pale, 'font-size':12 }, deg));
    }
    for (const s of [0, 20, 40, 60, 80]) group.append(svg('text', { x:x(s), y:166, fill:pale, 'font-size':12, 'text-anchor':s === 0 ? 'start' : s === 80 ? 'end' : 'middle' }, time(s).slice(0, 8)));
    const cursorX = x(read.cursor);
    group.append(svg('line', { x1:cursorX, x2:cursorX, y1:16, y2:142, stroke:grid, 'stroke-dasharray':'2 5' }));
    for (let i = 1; i < read.history.length; i += 1) {
      const a = read.history[i-1], b = read.history[i];
      // Do not imply continuity across the known outage.
      if (valid(a.temperature) && valid(b.temperature) && b.second-a.second <= fixture.interval) group.append(svg('line', {x1:x(a.second), x2:x(b.second), y1:y(a.temperature), y2:y(b.temperature), stroke:mint, 'stroke-width':2.4}));
    }
    read.history.forEach((item, i) => {
      if (!valid(item.temperature)) return;
      const current = i === read.history.length-1;
      group.append(svg('circle', { cx:x(item.second), cy:y(item.temperature), r:current ? 5.5 : 3.8, fill:item.temperature > fixture.temperatureLimit ? '#ff9d82' : mint, stroke:'#161d19', 'stroke-width':1.4 }));
    });
    if (!observed.length) group.append(svg('text', { x:350, y:67, 'text-anchor':'middle', fill:pale, 'font-size':17 }, 'No temperature observations'));
    const chart = $('trend');
    [...chart.querySelectorAll('g')].forEach(child => child.remove());
    chart.append(group);
  }
  function alerts(read) {
    const list = $('alert-list');
    list.replaceChildren();
    if (!read.alerts.length) {
      const item = document.createElement('li');
      item.className = 'empty';
      item.textContent = read.freshness === 'empty' ? 'Alert state unknown until the first observation.' : !read.alertsKnown ? 'No alert register in the latest observation.' : read.freshness === 'stale' ? 'No alerts in the last observation. Current state is unknown.' : 'No active alerts in this observation.';
      list.append(item);
      return;
    }
    read.alerts.forEach(alert => {
      const item = document.createElement('li');
      const severity = document.createElement('span');
      severity.className = 'event-level ' + alert.severity;
      severity.textContent = alert.severity;
      const body = document.createElement('span');
      body.className = 'event-copy';
      body.textContent = alert.description;
      const detail = document.createElement('small');
      detail.textContent = alert.asset + ' / ' + alert.id;
      body.append(detail);
      item.append(severity, body);
      list.append(item);
    });
  }
  function render() {
    const read = model.describe(state, fixture.staleAfter);
    const { snapshot, highest, freshness, age, cursor } = read;
    const stale = freshness === 'stale';
    const recovered = freshness === 'fresh' && read.recoveredAt === snapshot.second;
    const unknown = freshness === 'empty';
    const alertUnknown = !read.alertsKnown;
    $('lead').dataset.level = highest?.severity ?? (stale ? 'stale' : unknown || alertUnknown ? 'unknown' : 'clear');
    $('fresh').dataset.freshness = freshness;
    text('fresh-label', unknown ? 'No data' : stale ? 'Source stale' : recovered ? 'Fresh · recovered' : 'Current snapshot');
    text('source-time', snapshot ? time(snapshot.second) : 'Not available');
    text('source-age', age === null ? 'Not available' : age + ' s');
    text('clock', time(cursor));
    const intake = read.intake === 'duplicate' ? ' Duplicate ignored.' : read.intake === 'out-of-order' ? ' Older observation ignored.' : '';
    text('fresh-details', (stale ? 'Current conditions unknown. Last observation retained.' : recovered ? 'Newer source timestamp accepted after the gap.' : 'Expected cadence ' + fixture.interval + ' s. Stale when age exceeds ' + fixture.staleAfter + ' s.') + intake);
    text('incident-marker', stale ? 'Last known priority · not current' : 'Highest-priority event');
    text('incident-severity', highest ? (stale ? 'Last known ' : '') + highest.severity : unknown ? 'Unknown' : stale ? 'Unknown · stale' : alertUnknown ? 'Alert data unavailable' : 'Clear in this observation');
    text('incident-title', highest?.description ?? (unknown ? 'No observation received' : stale || alertUnknown ? 'No current incident status' : 'No active incidents'));
    text('incident-asset', highest?.asset ?? (unknown ? 'Waiting for the first timestamped packet' : 'East substation'));
    text('incident-detail', highest ? highest.value + ' ' + highest.unit + ' observed / ' + highest.threshold + ' ' + highest.unit + ' limit' + (stale ? ' · Current condition unverified' : '') : unknown ? 'Cannot infer clear or healthy without an observation.' : stale ? 'Last observation retained; do not infer healthy.' : alertUnknown ? 'The source timestamp is known; alert state is not.' : 'At ' + time(snapshot.second) + ' · Synthetic assets only');
    text('temperature', valid(snapshot?.temperature) ? snapshot.temperature : '—');
    text('load', valid(snapshot?.load) ? snapshot.load.toFixed(1) + ' MW' : '—');
    text('devices', valid(snapshot?.online) && valid(snapshot?.total) ? snapshot.online + ' / ' + snapshot.total : '—');
    text('events-title', stale ? 'Last known alerts' : 'Active alerts');
    text('alert-count', read.alertsKnown ? read.alerts.length : '—');
    $('alert-count').setAttribute('aria-label', stale ? 'Last known alert count' : 'Active alert count');
    alerts(read);
    trend(read);
    const marker = [...checkpoints].reverse().find(check => check.point.second <= cursor);
    checkpoints.forEach(check => check.button.setAttribute('aria-pressed', String(check === marker)));
    text('play', timer ? 'Pause replay' : cursor === fixture.duration ? 'Replay from start' : 'Play replay');
    $('step').disabled = cursor === fixture.duration || Boolean(timer);
    text('control-note', timer ? 'Playing · each step advances source time by 10 s.' : played ? 'Paused · use the checkpoints or play to continue.' : 'Paused on the critical event. All controls are local.');
    const summary = $('fresh-label').textContent + '. ' + $('incident-severity').textContent + '. ' + $('incident-title').textContent + (highest ? ', ' + highest.asset : '') + '.';
    if (summary !== announcement) { text('announcement', summary); announcement = summary; }
  }
  function pause() {
    if (timer !== null) window.clearInterval(timer);
    timer = null;
    played = true;
  }
  function step() {
    const next = Math.min(state.cursor + fixture.interval, fixture.duration);
    state = model.advance(state, next, fixture.packets[next], fixture.staleAfter);
    if (next === fixture.duration) pause();
    render();
  }
  function play() {
    if (document.hidden) return;
    played = true;
    if (state.cursor === fixture.duration) state = model.start();
    timer = window.setInterval(step, 1250 / Number($('speed').value));
    render();
  }
  $('step').addEventListener('click', () => { played = true; step(); });
  $('play').addEventListener('click', () => { if (timer) { pause(); render(); } else play(); });
  $('speed').addEventListener('change', () => { if (timer) { pause(); play(); } });
  $('restart').addEventListener('click', () => { pause(); state = model.start(); render(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && timer) { pause(); render(); } });
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  motion.addEventListener?.('change', event => { if (event.matches && timer) { pause(); render(); } });
  ['play', 'step', 'restart', 'speed'].forEach(id => { $(id).disabled = false; });
  render();
})();
