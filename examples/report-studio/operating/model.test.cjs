const test = require('node:test');
const assert = require('node:assert/strict');
require('./data.js');
const {compute, csv, usd} = require('./model.js');
const data = globalThis.anyvizReportData;
const fresh = () => JSON.parse(JSON.stringify(data));

test('FY, H1 and H2 exact sums and weighted AOV, with correct scope and ordered months', () => {
  const checks = {
    FY: [3_003_000, 34_790, '$86.32', 'Jan', 'Dec', 12],
    H1: [1_269_000, 15_310, '$82.89', 'Jan', 'Jun', 6],
    H2: [1_734_000, 19_480, '$89.01', 'Jul', 'Dec', 6],
  };
  for (const [scope, [revenue, orders, average, start, end, count]] of Object.entries(checks)) {
    const v = compute(data, scope);
    assert.deepEqual([v.revenue, v.orders, usd(v.aovCents), v.rows[0].month, v.rows.at(-1).month, v.rows.length], [revenue, orders, average, start, end, count]);
    assert.notEqual((v.rows.reduce((a, r) => a + r.aovCents, 0) / v.rows.length).toFixed(0), String(v.aovCents));
  }
});
test('CSV is the same selected-month rows and totals shown by the model, not a second calculation', () => {
  for (const scope of ['FY', 'H1', 'H2']) {
    const v = compute(data, scope);
    const lines = csv(v).trimEnd().split('\r\n');
    assert.equal(lines.length, v.rows.length + 2);
    assert.equal(lines[0], 'period,month,revenue_usd,orders,weighted_aov_usd');
    v.rows.forEach((r, i) => assert.equal(lines[i + 1], [scope, r.date, r.revenue, r.orders, (r.aovCents / 100).toFixed(2)].join(',')));
    assert.equal(lines.at(-1), [scope, 'TOTAL', v.revenue, v.orders, (v.aovCents / 100).toFixed(2)].join(','));
    assert.doesNotMatch(csv(v), /return|channel/i);
  }
});
test('North leads H2 size, West leads arithmetic change, and mutation changes both numerics and prose', () => {
  const v = compute(data, 'H2');
  assert.deepEqual(v.regions[0], {name: 'North', revenue: 540000, delta: 129000});
  assert.deepEqual(v.deltas[0], {name: 'West', revenue: 474000, delta: 130000});
  assert.match(v.regionalClaim, /North \(\$540,000\)/);
  assert.match(v.deltaClaim, /West \(\+\$130,000\)/);

  const d = fresh();
  d.regions[0].h2_revenue_usd += 750;
  d.regions[1].h2_revenue_usd -= 750;
  const after = compute(d, 'H2');
  assert.deepEqual(after.deltas[0], {name: 'North', revenue: 540750, delta: 129750});
  assert.match(after.deltaClaim, /North \(\+\$129,750\)/);
  assert.equal(after.revenue, v.revenue);
});
test('annual rank and any accessibility-visible prose follows a swapped leader; H1/H2 withhold annual allocations', () => {
  const d = fresh();
  [d.channels[0].revenue_usd, d.channels[1].revenue_usd] = [d.channels[1].revenue_usd, d.channels[0].revenue_usd];
  const v = compute(d, 'FY');
  assert.equal(v.channels[0].name, 'Marketplace');
  assert.equal(v.channels[0].revenue, 1261200);
  assert.match(v.channelClaim, /Marketplace \(\$1,261,200, 42\.0% of FY revenue\)/);
  assert.doesNotMatch(v.channelClaim, /Direct/);
  for (const scope of ['H1', 'H2']) {
    const half = compute(d, scope);
    assert.deepEqual(half.channels, []);
    assert.match(half.channelClaim, /annual only/);
  }
});
test('reconciliation catches an exact dollar of drift per grain without fabricating estimates', () => {
  const d = fresh();
  d.regions[0].h2_revenue_usd += 1;
  d.channels[0].revenue_usd -= 1;
  const v = compute(d, 'FY');
  assert.equal(v.revenue, 3003000);
  assert.match(v.regionIssue, /do not reconcile/);
  assert.match(v.channelIssue, /do not reconcile/);
  assert.deepEqual([v.regions, v.deltas, v.channels], [[],[],[]]);
});
test('missing data and partial invalid input are distinguished', () => {
  const d = fresh();
  d.monthly.pop();
  assert.throws(() => compute(d, 'FY'), /incomplete/);
  d.monthly[0].orders = -2;
  assert.throws(() => compute(d, 'FY'), /invalid/);
  assert.throws(() => compute(data, 'Q1'), /Unknown report period/);
  assert.throws(() => compute(null, 'FY'), /missing or unreadable/);
  const partial = fresh();
  delete partial.regions;
  const v = compute(partial, 'FY');
  assert.match(v.regionIssue, /missing or invalid/);
  assert.equal(v.channels[0].name, 'Direct');
});
test('zero-order periods qualify AOV; individual zero-order months still have truthful exact rows', () => {
  const d = fresh();
  for (const row of d.monthly.slice(0, 6)) row.orders = 0;
  const firstHalf = compute(d, 'H1');
  assert.equal(firstHalf.aovCents, null);
  assert.equal(usd(firstHalf.aovCents), 'Unavailable');
  assert.match(csv(firstHalf), /H1,TOTAL,1269000,0,\r\n$/);
  const year = compute(d, 'FY');
  assert.equal(usd(year.aovCents), '$154.16');
  assert.equal(year.rows.slice(0, 6).every(r => r.aovCents === null), true);
});
test('negative and tied geographic changes do not create a fictitious unique winner', () => {
  const d = fresh();
  d.regions[0].h2_revenue_usd += 500;
  d.regions[1].h2_revenue_usd -= 500;
  let v = compute(d, 'H2');
  assert.match(v.deltaClaim, /Joint .*North and West/);
  // Make every region's second-half change negative while keeping the grain totals reconciled.
  d.regions.forEach(r => { r.h2_revenue_usd = r.h1_revenue_usd - 1500; });
  d.monthly.slice(6).forEach(r => { r.revenue_usd = 210500; });
  v = compute(d, 'H2');
  assert.match(v.deltaClaim, /No region contributed positive/);
  assert.ok(v.deltas.every(r => r.delta < 0));
});
test('sort is invariant to source ordering, and tied channels share rather than fabricate rank', () => {
  const d = fresh();
  for (const k of ['monthly','regions','channels']) d[k].reverse();
  assert.deepEqual(compute(data,'H2'), compute(d,'H2'));
  assert.deepEqual(compute(data,'FY'), compute(d,'FY'));
  const tied = fresh();
  tied.channels[0].revenue_usd = tied.channels[1].revenue_usd = 1080600;
  assert.match(compute(tied,'FY').channelClaim,/Joint .*Direct and Marketplace/);
});
test('free text in dimension names remains separate from the export; no formula-bearing cells', () => {
  const d = fresh();
  d.regions[0].region = '=9+9, <North & "West">';
  d.channels[0].channel = '@Direct, "Q1"';
  const v = compute(d,'FY');
  assert.match(v.regionalClaim, /<North & "West">/);
  assert.match(v.channelClaim, /@Direct, "Q1"/);
  assert.doesNotMatch(csv(v), /=9\+9|@Direct|<North|& "West"/);
  assert.equal(v.maxMonthlyRevenue,336000);
  assert.equal(compute(data,'H1').maxMonthlyRevenue,336000);
});
