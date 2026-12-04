/* One pure computed view used by the operating report and its tests. */
(function (root, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.anyvizOperating = api;
})(globalThis, function () {
  'use strict';
  const names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const ranges = { FY: [0, 12], H1: [0, 6], H2: [6, 12] };
  const number = new Intl.NumberFormat('en-US');
  const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
  const whole = (value) => currency.format(value);
  const usd = (valueInCents) => valueInCents == null ? 'Unavailable' : '$' + number.format(Math.floor(valueInCents / 100)) + '.' + String(valueInCents % 100).padStart(2, '0');
  const pct = n => n == null ? 'Unavailable' : (n * 100).toFixed(1) + '%';
  const dollars = row => row.revenue_usd;
  const sum = (rows, getter) => rows.reduce((a, r) => a + getter(r), 0);
  const bounded = n => Number.isSafeInteger(n) && n >= 0 && n <= 1_000_000_000_000;
  const named = n => typeof n === 'string' && n.trim() === n && n.length > 0 && n.length <= 48;
  const sortRank = (rows, key) => [...rows].sort((a, b) => b[key] - a[key] || a.name.localeCompare(b.name, 'en'));
  const ratioCents = (sumRevenue, sumOrders) => {
    // Round the exact ratio only once, to cents; never average rounded monthly values.
    return sumOrders ? Number((BigInt(sumRevenue) * 200n + BigInt(sumOrders)) / (BigInt(sumOrders) * 2n)) : null;
  };
  const describeRank = (rows, key, description, display = whole) => {
    if (!rows.length) return 'No ' + description + ' data.';
    const tied = rows.filter(r => r[key] === rows[0][key]);
    if (key === 'delta' && rows[0][key] <= 0) return 'No region contributed positive H2 vs H1 revenue change.';
    const prefix = tied.length > 1 ? 'Joint ' : '';
    const teams = tied.map(r => r.name).join(' and ');
    return prefix + description + ': ' + teams + ' (' + display(rows[0][key]) + ').';
  };
  const signed = n => (n > 0 ? '+' : n < 0 ? '−' : '') + whole(Math.abs(n));
  function validateNames(rows, field) {
    return Array.isArray(rows) && rows.length > 0 && rows.length <= 1000 &&
      rows.every(row => row && named(row[field])) &&
      new Set(rows.map(row => row[field].toLowerCase())).size === rows.length;
  }
  function compute(source, scope) {
    if (!Object.hasOwn(ranges, scope)) throw new Error('Unknown report period.');
    const [start, end] = ranges[scope];
    if (!source || !Number.isInteger(source.year) || source.year < 1900 || source.year > 2200 || !Array.isArray(source.monthly))
      throw new Error('The monthly ledger is missing or unreadable.');
    const monthMap = new Map();
    for (const row of source.monthly) {
      if (!row || !names.includes(row.month) || monthMap.has(row.month) || !bounded(row.revenue_usd) || !bounded(row.orders))
        throw new Error('The monthly ledger has an invalid amount, order count or duplicate month.');
      monthMap.set(row.month, row);
    }
    if (names.some(m => !monthMap.has(m))) throw new Error('The monthly ledger is incomplete. No figures are shown for an unverified period.');
    const ledger = names.map(m => monthMap.get(m));
    const h1 = sum(ledger.slice(0, 6), dollars), h2 = sum(ledger.slice(6), dollars);
    const rows = ledger.slice(start, end).map((r, i) => ({
      month: r.month, date: source.year + '-' + String(start + i + 1).padStart(2, '0'),
      revenue: r.revenue_usd, orders: r.orders, aovCents: ratioCents(r.revenue_usd, r.orders),
    }));
    const revenue = sum(rows, r => r.revenue), orders = sum(rows, r => r.orders);
    const aovCents = ratioCents(revenue, orders);
    const scopeLabel = (scope === 'FY' ? 'Full year' : scope === 'H1' ? 'First half' : 'Second half') + ' ' + source.year;
    const dateLabel = names[start] + '–' + names[end - 1] + ' ' + source.year;

    let regions = [], deltas = [], regionIssue = null;
    if (!validateNames(source.regions, 'region') || !source.regions.every(r => bounded(r.h1_revenue_usd) && bounded(r.h2_revenue_usd))) {
      regionIssue = 'Region data is missing or invalid. The verified monthly ledger is still available.';
    } else if (sum(source.regions, r => r.h1_revenue_usd) !== h1 || sum(source.regions, r => r.h2_revenue_usd) !== h2) {
      regionIssue = 'Region totals do not reconcile to monthly revenue by half. Regional comparisons are withheld.';
    } else {
      regions = sortRank(source.regions.map(r => ({
        name: r.region, revenue: scope === 'H1' ? r.h1_revenue_usd : scope === 'H2' ? r.h2_revenue_usd : r.h1_revenue_usd + r.h2_revenue_usd,
        delta: r.h2_revenue_usd - r.h1_revenue_usd,
      })), 'revenue');
      deltas = sortRank(regions, 'delta');
    }

    let channels = [], channelIssue = null;
    if (scope !== 'FY') {
      channelIssue = 'Channel totals are annual only. They cannot be filtered to this half or crossed with months. Choose Full year to see the FY breakdown.';
    } else if (!validateNames(source.channels, 'channel') || !source.channels.every(r => bounded(r.revenue_usd))) {
      channelIssue = 'Annual channel data is missing or invalid. No channel ranking is shown.';
    } else if (sum(source.channels, dollars) !== h1 + h2) {
      channelIssue = 'Annual channel totals do not reconcile to annual monthly revenue. The ranking is withheld.';
    } else if (!revenue) {
      channelIssue = 'Annual revenue is zero. Channel shares and a meaningful leader are unavailable.';
    } else {
      channels = sortRank(source.channels.map(r => ({ name: r.channel, revenue: r.revenue_usd, share: r.revenue_usd / revenue })), 'revenue');
    }
    const regionalClaim = regions.length && !revenue ? 'No regional revenue was recorded in this period.' :
      describeRank(regions, 'revenue', 'Largest region by ' + scope + ' revenue');
    const deltaClaim = describeRank(deltas, 'delta', 'Largest positive H2–H1 contribution', signed);
    const first = rows[0], last = rows.at(-1);
    const trendChange = last.revenue - first.revenue;
    const trendClaim = 'Monthly revenue ' + (trendChange ? (trendChange > 0 ? 'rose' : 'fell') : 'was unchanged') +
      ' from ' + whole(first.revenue) + ' in ' + first.month + ' to ' + whole(last.revenue) + ' in ' + last.month + '.';
    const channelClaim = channels.length ? describeRank(channels, 'revenue', 'Largest annual channel',
      value => whole(value) + ', ' + pct(value / revenue) + ' of FY revenue') : channelIssue;
    return {
      scope, scopeLabel, dateLabel, year: source.year, revenue, orders, aovCents, rows, regions, deltas, channels,
      regionIssue, channelIssue, regionalClaim, deltaClaim, trendClaim, channelClaim, h1, h2,
      maxMonthlyRevenue: Math.max(...ledger.map(dollars)),
    };
  }
  function csv(view) {
    const data = view.rows.map(r => [view.scope, r.date, r.revenue, r.orders, r.aovCents == null ? '' : (r.aovCents / 100).toFixed(2)]);
    data.push([view.scope, 'TOTAL', view.revenue, view.orders, view.aovCents == null ? '' : (view.aovCents / 100).toFixed(2)]);
    return ['period,month,revenue_usd,orders,weighted_aov_usd', ...data.map(r => r.join(','))].join('\r\n') + '\r\n';
  }
  return { compute, csv, whole, usd, number, pct, signed };
});
