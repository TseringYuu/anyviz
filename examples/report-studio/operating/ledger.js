(function () {
  'use strict';
  const $ = id => document.getElementById(id);
  const ns = 'http://www.w3.org/2000/svg';
  const chart = $('trend-chart');
  const model = globalThis.anyvizOperating;
  let current = null, objectURL = null;

  const txt = (id, text) => { $(id).textContent = text; };
  function element(tag, text, cls) {
    const el = document.createElement(tag);
    if (text != null) el.textContent = text;
    if (cls) el.className = cls;
    return el;
  }
  function svgEl(tag, attrs, text) {
    const el = document.createElementNS(ns, tag);
    for (const [k, value] of Object.entries(attrs)) el.setAttribute(k, value);
    if (text != null) el.textContent = text;
    return el;
  }
  const shortCurrency = n => '$' + new Intl.NumberFormat('en-US', { notation: 'compact', maximumFractionDigits: 1 }).format(n);

  function plot(view) {
    if (!view) return;
    const width = Math.max(240, Math.floor(chart.clientWidth));
    const height = width < 410 ? 168 : 220;
    const size = view.rows.length;
    const inset = { left: width < 345 ? 43 : 50, right: 19, top: 24, bottom: 24 };
    const floor = height - inset.bottom;
    const max = Math.max(1000, view.maxMonthlyRevenue);
    const magnitude = 10 ** Math.floor(Math.log10(max));
    const ceiling = Math.ceil(max / magnitude) * magnitude;
    const X = i => inset.left + i * (width - inset.left - inset.right) / (size - 1);
    const Y = value => floor - (floor - inset.top) * value / ceiling;
    const fig = svgEl('svg', { viewBox: '0 0 ' + width + ' ' + height, role: 'img', 'aria-labelledby': 'trend-svg-title', 'aria-describedby': 'trend-svg-desc' });
    fig.append(
      svgEl('title', { id: 'trend-svg-title' }, view.scopeLabel + ' monthly revenue, US dollars'),
      svgEl('desc', { id: 'trend-svg-desc' }, view.trendClaim + ' ' + view.rows.map(r => r.month + ' ' + model.whole(r.revenue)).join('; ') + '.'),
    );
    for (let i = 0; i <= 4; i++) {
      const total = ceiling * i / 4;
      const y = Y(total);
      fig.append(
        svgEl('line', { class: 'graph-grid' + (!i ? ' graph-baseline' : ''), x1: inset.left, x2: width - inset.right, y1: y, y2: y }),
        svgEl('text', { class: 'graph-label', x: inset.left - 7, y: y + 4, 'text-anchor': 'end' }, shortCurrency(total))
      );
    }
    const points = view.rows.map((r, i) => [X(i), Y(r.revenue)]);
    const trajectory = points.map(p => p.join(',')).join(' ');
    fig.append(
      svgEl('polygon', { class: 'graph-fill', points: X(0) + ',' + floor + ' ' + trajectory + ' ' + X(size - 1) + ',' + floor }),
      svgEl('polyline', { class: 'graph-line', points: trajectory }),
    );
    const last = view.rows.at(-1);
    view.rows.forEach((r, i) => {
      const point = svgEl('circle', { class: 'graph-point' + (i === size - 1 ? ' last' : ''), cx: X(i), cy: Y(r.revenue), r: i === size - 1 ? 4.4 : 2.8 });
      point.append(svgEl('title', {}, r.month + ' ' + model.whole(r.revenue)));
      fig.append(point);
      const step = Math.ceil(size * 32 / (width - 58));
      if ((!i || i === size - 1 || (i % step === 0 && i < size - 1 - (step - 1)))) {
        fig.append(svgEl('text', { class: 'graph-label', y: floor + 19, x: X(i), 'text-anchor': 'middle' }, r.month));
      }
    });
    fig.append(svgEl('text', { class: 'graph-label graph-last', y: Y(last.revenue) - 12, x: X(size - 1), 'text-anchor': 'end' }, shortCurrency(last.revenue)));
    chart.replaceChildren(fig);
  }

  function ranking(id, entries, key, label, compare) {
    const list = element('ul', null, 'rank-list');
    list.setAttribute('aria-label', label);
    list.setAttribute('role', 'list');
    const max = Math.max(0, ...entries.map(r => r[key]));
    const min = Math.min(0, ...entries.map(r => r[key]));
    const lo = compare ? min : 0;
    const scale = n => 100 * (n - lo) / (max - lo || 1);
    const zero = scale(0);
    entries.forEach(r => {
      const row = element('li');
      const bar = element('span', null, 'track' + (compare ? ' sign' : '') + (r[key] < 0 ? ' negative' : ''));
      bar.style.setProperty('--begin', Math.min(zero, scale(r[key])) + '%');
      bar.style.setProperty('--extent', Math.abs(scale(r[key]) - zero) + '%');
      bar.style.setProperty('--zero', zero + '%');
      bar.setAttribute('aria-hidden', 'true');
      const amount = compare ? model.signed(r[key]) : model.whole(r[key]);
      const value = element('span', r.share == null ? amount : amount + ' · ' + model.pct(r.share), 'rank-number');
      row.append(element('span', r.name, 'rank-name'), bar, value);
      list.append(row);
    });
    $(id).replaceChildren(...(entries.length ? [list] : []));
  }

  function ledgerRow(name, revenue, orders, aovCents) {
    const tr = element('tr');
    const heading = element('th', name);
    heading.scope = 'row';
    tr.append(heading, element('td', model.whole(revenue)), element('td', model.number.format(orders)), element('td', model.usd(aovCents)));
    return tr;
  }

  function cleanDownload() {
    if (objectURL) URL.revokeObjectURL(objectURL);
    objectURL = null;
    $('csv-link').removeAttribute('href');
    $('csv-link').removeAttribute('download');
  }

  function render(scope) {
    cleanDownload();
    try {
      current = model.compute(globalThis.anyvizReportData, scope);
    } catch (error) {
      current = null;
      $('report').hidden = true;
      $('error').hidden = false;
      txt('error', model ? error.message : 'The report code is missing. Keep this HTML and all its companion files together.');
      return;
    }
    const v = current;
    $('error').hidden = true;
    $('report').hidden = false;

    txt('snapshot-period', v.scopeLabel + ' / ' + v.dateLabel);
    txt('revenue', model.whole(v.revenue));
    txt('orders', model.number.format(v.orders));
    txt('aov', model.usd(v.aovCents));
    txt('trend-copy', v.trendClaim);
    plot(v);

    $('region-issue').hidden = !v.regionIssue;
    txt('region-issue', v.regionIssue || '');
    $('region-panels').hidden = !!v.regionIssue;
    $('period-ranking').replaceChildren(document.createTextNode('Revenue '), element('span', v.scopeLabel, 'scope'));
    txt('region-claim', v.regionalClaim);
    txt('delta-claim', v.deltaClaim);
    txt('net-change', 'Net across all regions: ' + model.signed(v.h2 - v.h1) + '. Contribution is an arithmetic difference, not an explanation of why revenue changed.');
    ranking('region-rank', v.regions, 'revenue', 'Region revenue, ' + v.scopeLabel + '. Sorted from largest to smallest.', false);
    ranking('delta-rank', v.deltas, 'delta', 'Region contribution. H2 revenue minus H1 revenue, from highest to lowest.', true);

    txt('ledger-caption', v.rows.length + ' monthly rows · ' + v.dateLabel + ' · currency USD');
    txt('table-caption', 'Monthly ledger, ' + v.scopeLabel + ', revenue and weighted AOV in US dollars.');
    $('ledger-rows').replaceChildren(...v.rows.map(r => ledgerRow(r.month, r.revenue, r.orders, r.aovCents)));
    $('ledger-total').replaceChildren(ledgerRow('Total', v.revenue, v.orders, v.aovCents));
    objectURL = URL.createObjectURL(new Blob([model.csv(v)], { type: 'text/csv;charset=utf-8' }));
    $('csv-link').href = objectURL;
    $('csv-link').download = 'anyviz-commerce-' + v.year + '-' + v.scope.toLowerCase() + '.csv';

    txt('channel-claim', v.channelClaim);
    $('channel-claim').classList.toggle('notice', !!v.channelIssue);
    ranking('channel-rank', v.channels, 'revenue', 'Full-year channel revenue and share, ' + v.year + ', from highest to lowest.', false);
    txt('channel-note', v.channels.length ? 'FY ' + v.year + ' channel totals reconcile to the FY ledger. The source has no month-by-channel rows.' : '');
    txt('announcement', v.scopeLabel + ': revenue ' + model.whole(v.revenue) + '; ' + model.number.format(v.orders) + ' orders; weighted average order value ' + model.usd(v.aovCents) + '.');
  }

  for (const input of document.querySelectorAll('input[name=period]')) {
    input.addEventListener('change', event => render(event.currentTarget.value));
  }
  // On restore, honor the browser's actual checked state rather than assuming FY.
  render(document.querySelector('input[name=period]:checked').value);
  if ('ResizeObserver' in globalThis) {
    new ResizeObserver(() => {
      const width = chart.clientWidth;
      if (current && width && Number(chart.firstElementChild?.viewBox.baseVal.width) !== width) plot(current);
    }).observe(chart);
  } else window.addEventListener('resize', () => plot(current));
})();
