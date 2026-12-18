// Pass this function directly to browser evaluation (e.g. page.evaluate(inspectSvgGeometry, request)).
// Include only marks expected to preserve aspect, regardless of their source shape.
export function inspectSvgGeometry({selectors, tolerance = 0.01}) {
  if (!Array.isArray(selectors) || !selectors.length || !(tolerance >= 0 && tolerance < 1))
    throw new TypeError('Provide selectors and a relative tolerance in [0, 1).');
  return selectors.flatMap(selector => {
    const marks = [...document.querySelectorAll(selector)];
    if (!marks.length) return [{selector, status: 'missing'}];
    return marks.map((mark, index) => {
      const m = mark.getScreenCTM?.();
      const box = mark.getBoundingClientRect();
      const css = getComputedStyle(mark);
      if (!m || !box.width || !box.height || css.visibility !== 'visible' ||
          ![m.a,m.b,m.c,m.d].every(Number.isFinite))
        return {selector, index, status: 'not-measurable'};
      const x = Math.hypot(m.a,m.b), y = Math.hypot(m.c,m.d);
      if (!x || !y) return {selector, index, status: 'not-measurable'};
      const scaleError = 1 - Math.min(x,y)/Math.max(x,y);
      const shear = Math.abs((m.a/x)*(m.c/y) + (m.b/x)*(m.d/y));
      return {selector, index, status: Math.max(scaleError,shear) <= tolerance ? 'pass' : 'distorted',
              scaleError, shear, width: box.width, height: box.height};
    });
  });
}

// Evaluate in the rendered browser, with decorations enabled and a known snapshot.
// Rectangles are conservative layout bounds, not paint bounds.
export function inspectOrnamentLanes(request) {
  const {lanes, protected: protectedSelectors} = request ?? {};
  const selectors = group => Array.isArray(group) && group.length &&
    group.every(q => typeof q === 'string' && q.trim());
  if (!selectors(lanes) || !selectors(protectedSelectors))
    throw new TypeError('Provide lane and protected selector lists.');

  const findings = [];
  const collect = (group, role) => {
    const unique = new Set(), measured = [];
    for (const selector of group) {
      const items = [...document.querySelectorAll(selector)];
      if (!items.length) findings.push({role, selector, status: 'missing'});
      for (const [index, node] of items.entries()) {
        if (unique.has(node)) continue;
        unique.add(node);
        const {left, top, right, bottom} = node.getBoundingClientRect();
        const style = getComputedStyle(node);
        const ref = {role, selector, index};
        if (![left, top, right, bottom].every(Number.isFinite) || right <= left ||
            bottom <= top || style.visibility !== 'visible') {
          findings.push({...ref, status: 'not-measurable'});
          continue;
        }
        if (role === 'lane') {
          const clips = value => value === 'clip' || value === 'hidden';
          if (!clips(style.overflowX) || !clips(style.overflowY))
            findings.push({...ref, status: 'unclipped'});
          if (style.pointerEvents !== 'none' || node.getAttribute('aria-hidden') !== 'true')
            findings.push({...ref, status: 'not-decorative-wrapper'});
        }
        measured.push({ref, left, top, right, bottom});
      }
    }
    return measured;
  };

  const material = collect(lanes, 'lane');
  const evidence = collect(protectedSelectors, 'protected');
  const intersects = (a, b) => Math.min(a.right,b.right) > Math.max(a.left,b.left) &&
    Math.min(a.bottom,b.bottom) > Math.max(a.top,b.top);
  const compare = (lane, other) => {
    if (intersects(lane, other))
      findings.push({...lane.ref, status: 'overlap', other: other.ref});
  };
  for (const [i, lane] of material.entries()) {
    for (const other of material.slice(i+1)) compare(lane, other);
    for (const other of evidence) compare(lane, other);
  }
  return {status: findings.length ? 'fail' : 'pass', findings};
}

// Run this browser-evaluable fit probe after document.fonts.ready.
// All boxes and seam rectangles use viewport-relative CSS-pixel coordinates.
// Use tight content boxes for scopes and only displayed fields/rows as targets.
export function inspectWallboardFit({frame, blocks, forbidden = []}) {
  const selector = x => typeof x === 'string' && !!x.trim();
  const rect = r => r && [r.left,r.top,r.right,r.bottom].every(Number.isFinite) &&
    r.left < r.right && r.top < r.bottom;
  const field = f => selector(f) || Array.isArray(f) && f.length > 1 &&
    f.every(selector) && new Set(f).size === f.length;
  const edges = ['top','right','bottom','left'];
  const validInterior = i => i && selector(i.surface) && Array.isArray(i.content) &&
    i.content.length && i.content.every(selector) &&
    edges.every(edge => Number.isFinite(i.minimum?.[edge]) && i.minimum[edge] >= 0);
  const validBlock = b => b && selector(b.scope) &&
    Array.isArray(b.readouts ?? []) && (b.readouts ?? []).every(field) &&
    (b.interior === undefined || validInterior(b.interior)) &&
    (b.rows === undefined || b.rows && selector(b.rows.selector) &&
      Number.isSafeInteger(b.rows.expected) && b.rows.expected >= 0) &&
    (b.rows !== undefined || b.interior !== undefined || b.readouts?.length);
  if (!selector(frame) || !Array.isArray(blocks) || !blocks.length ||
      !blocks.every(validBlock) || !Array.isArray(forbidden) || !forbidden.every(rect))
    throw new TypeError('Provide a frame, inspected blocks, and optional forbidden rectangles.');

  const findings = [], insets = [];
  const finish = () => ({status:findings.length ? 'fail' : 'pass', findings, insets});
  if (document.fonts?.status !== 'loaded') {
    findings.push({status:'fonts-not-ready'});
    return finish();
  }
  const one = (root, query) => {
    const items = root.querySelectorAll(query);
    if (items.length === 1) return items[0];
    findings.push({selector:query, status:items.length ? 'ambiguous' : 'missing'});
  };
  const rendered = (node, selector) => {
    const box = node?.getBoundingClientRect();
    if (rect(box) && getComputedStyle(node).visibility === 'visible') return box;
    if (node) findings.push({selector,status:'not-measurable'});
  };
  const heightOf = r => (Number.isFinite(r.height) ? r.height : r.bottom - r.top);
  const fits = (outer,b) => b.left >= outer.left && b.right <= outer.right &&
    b.top >= outer.top && b.bottom <= outer.bottom;
  const sharedLine = rects => {
    for (let i = 0; i < rects.length; i++) {
      for (let j = i + 1; j < rects.length; j++) {
        const a = rects[i], b = rects[j];
        const overlap = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        const minH = Math.min(heightOf(a), heightOf(b));
        if (!(minH > 0 && overlap >= minH * 0.5)) return false;
      }
    }
    return true;
  };
  const intersects = (a,b) => Math.max(a.left,b.left) < Math.min(a.right,b.right) &&
    Math.max(a.top,b.top) < Math.min(a.bottom,b.bottom);
  const clips = v => v === 'hidden' || v === 'clip' || v === 'auto' || v === 'scroll';
  const checkAncestors = (node, scopeEl, box, info, allowScroll) => {
    let cur = node?.parentElement;
    while (cur && cur !== scopeEl && cur !== document.documentElement) {
      if (!allowScroll.has(cur)) {
        const st = getComputedStyle(cur);
        if (clips(st?.overflowX) || clips(st?.overflowY)) {
          const ancBox = cur.getBoundingClientRect?.();
          if (rect(ancBox) && !fits(ancBox, box)) {
            findings.push({...info, status: 'clipped-by-ancestor'});
            return;
          }
        }
      }
      cur = cur.parentElement;
    }
  };
  const check = (box, scope, viewport, info, node, scopeEl, allowScroll) => {
    if (!fits(scope,box) || !fits(viewport,box))
      findings.push({...info,status:'clipped'});
    if (node) checkAncestors(node, scopeEl, box, info, allowScroll);
    if (forbidden.some(obstacle=>intersects(obstacle,box)))
      findings.push({...info,status:'obstructed'});
  };
  const viewport = rendered(one(document, frame), frame);
  if (!viewport) return finish();
  for (const block of blocks) {
    const scoped = one(document, block.scope);
    const scope = rendered(scoped, block.scope);
    if (!scope) continue;
    const allowScroll = new Set(
      (Array.isArray(block.allowScroll) ? block.allowScroll : [])
        .flatMap(q => [...scoped.querySelectorAll(q)])
    );
    if (block.interior) {
      const {surface:query, content, minimum} = block.interior;
      const owner = one(document,query);
      const surface = rendered(owner,query);
      if (surface) {
        const occupied = [];
        for (const selector of content) {
          const matched = [...owner.querySelectorAll(selector)];
          if (!matched.length) findings.push({scope:query,selector,status:'missing'});
          for (const node of matched) {
            const bounds = rendered(node,selector);
            if (bounds) {
              occupied.push(bounds);
              check(bounds, surface, viewport, {selector,role:'interior-content'}, node, owner, allowScroll);
            }
          }
        }
        if (occupied.length) {
          const nearest = {
            top: Math.min(...occupied.map(r=>r.top)) - surface.top,
            right: surface.right - Math.max(...occupied.map(r=>r.right)),
            bottom: surface.bottom - Math.max(...occupied.map(r=>r.bottom)),
            left: Math.min(...occupied.map(r=>r.left)) - surface.left,
          };
          insets.push({surface:query, actual:nearest});
          for (const edge of edges) {
            if (nearest[edge] < minimum[edge])
              findings.push({surface:query,edge,status:'interior-inset',actual:nearest[edge],minimum:minimum[edge]});
          }
        }
      }
    }
    for (const item of block.readouts ?? []) {
      const fields = Array.isArray(item) ? item : [item];
      const lineBoxes = [];
      for (const query of fields) {
        const node = one(scoped, query);
        if (!rendered(node, query)) continue;
        if (Number.isFinite(node.clientWidth) && node.clientWidth > 0 &&
            (node.scrollWidth > node.clientWidth + 1 || node.scrollHeight > node.clientHeight + 1)) {
          findings.push({selector:query,status:'overflowing',role:'readout'});
        }
        const range = document.createRange();
        range.selectNodeContents(node);
        const boxes = [...range.getClientRects()].filter(rect);
        if (!boxes.length) {
          findings.push({selector:query,status:'text-not-measurable'});
          continue;
        }
        if (!sharedLine(boxes)) findings.push({selector:query,status:'wrapped-token'});
        lineBoxes.push(...boxes);
        for (const box of boxes) check(box, scope, viewport, {selector:query,role:'readout'}, node, scoped, allowScroll);
      }
      if (fields.length > 1 && lineBoxes.length && !sharedLine(lineBoxes))
        findings.push({selectors:fields,status:'split-fields'});
    }
    if (block.rows) {
      const {selector:query, expected} = block.rows;
      const rows = [...scoped.querySelectorAll(query)];
      if (rows.length !== expected)
        findings.push({scope:block.scope,selector:query,status:'row-count',actual:rows.length,expected});
      for (const [index,row] of rows.entries()) {
        const box = rendered(row, query);
        if (box) {
          if (Number.isFinite(row.clientHeight) && row.clientHeight > 0 &&
              row.scrollHeight > row.clientHeight + 1) {
            findings.push({selector:query,index,role:'row',status:'overflowing'});
          }
          check(box, scope, viewport, {selector:query,index,role:'row'}, row, scoped, allowScroll);
        }
      }
    }
  }
  return finish();
}

// Verify rendered typography hierarchy, settled font sizes, and 0-9 tabular digit advance consistency.
export function inspectWallboardTypography({roles = {}, tabular = [], minLabelSize = 9, tolerancePx = 0.5, measureDigits} = {}) {
  const hasRoles = roles && typeof roles === 'object' && Object.keys(roles).length > 0;
  const hasTabular = Array.isArray(tabular) && tabular.length > 0;
  if (!hasRoles && !hasTabular)
    throw new TypeError('Provide typography roles and/or tabular numeric selectors.');

  const findings = [];
  const summary = {roles: {}, tabular: []};
  if (document.fonts?.status !== 'loaded') {
    findings.push({status: 'fonts-not-ready'});
    return {status: 'fail', findings, summary};
  }

  for (const [role, spec] of Object.entries(roles)) {
    const query = typeof spec === 'string' ? spec : spec?.selector;
    const minSize = typeof spec === 'object' && Number.isFinite(spec?.minSize) ? spec.minSize : minLabelSize;
    if (typeof query !== 'string' || !query.trim())
      throw new TypeError(`Invalid typography selector for role ${role}.`);
    const nodes = [...document.querySelectorAll(query)];
    if (!nodes.length) {
      findings.push({role, selector: query, status: 'missing'});
      continue;
    }
    const styles = nodes.map(node => {
      const st = getComputedStyle(node);
      return {
        fontSize: parseFloat(st.fontSize),
        fontWeight: String(st.fontWeight),
        lineHeight: String(st.lineHeight),
        fontFamily: String(st.fontFamily),
      };
    });
    summary.roles[role] = styles[0];
    for (const [index, st] of styles.entries()) {
      if (!(st.fontSize >= minSize)) {
        findings.push({role, selector: query, index, status: 'below-min-size', fontSize: st.fontSize, minSize});
      }
    }
  }

  if (summary.roles.focalTitle && summary.roles.supportTitle) {
    const a = summary.roles.focalTitle, b = summary.roles.supportTitle;
    if (a.fontSize === b.fontSize && a.fontWeight === b.fontWeight && a.lineHeight === b.lineHeight) {
      findings.push({status: 'indistinct-title-hierarchy', roles: ['focalTitle', 'supportTitle']});
    }
  }

  const measureWithDom = node => {
    const st = getComputedStyle(node);
    const host = document.createElement('span');
    host.style.cssText = 'position:fixed;left:-9999px;top:-9999px;visibility:hidden;white-space:pre;pointer-events:none;';
    host.style.fontFamily = st.fontFamily;
    host.style.fontSize = st.fontSize;
    host.style.fontWeight = st.fontWeight;
    host.style.fontVariantNumeric = st.fontVariantNumeric;
    host.style.fontFeatureSettings = st.fontFeatureSettings;
    host.style.letterSpacing = st.letterSpacing;
    const spans = '0123456789'.split('').map(d => {
      const s = document.createElement('span');
      s.textContent = d;
      host.appendChild(s);
      return s;
    });
    document.body.appendChild(host);
    try {
      return spans.map(s => s.getBoundingClientRect().width);
    } finally {
      host.remove();
    }
  };

  for (const query of tabular) {
    const nodes = [...document.querySelectorAll(query)];
    if (!nodes.length) {
      findings.push({selector: query, status: 'missing'});
      continue;
    }
    for (const [index, node] of nodes.entries()) {
      const text = (node.textContent ?? '').trim();
      if (/\b(?:NaN|Infinity|undefined)\b/.test(text)) {
        findings.push({selector: query, index, status: 'invalid-numeric-text', text});
      }
      if (Number.isFinite(node.clientWidth) && node.clientWidth > 0 && node.scrollWidth > node.clientWidth + 1) {
        findings.push({selector: query, index, status: 'truncated-numeral'});
      }
      const widths = measureDigits ? measureDigits(node) : measureWithDom(node);
      if (Array.isArray(widths) && widths.length === 10 && widths.every(Number.isFinite)) {
        const spread = Math.max(...widths) - Math.min(...widths);
        summary.tabular.push({selector: query, index, spread});
        if (spread > tolerancePx) {
          findings.push({selector: query, index, status: 'non-tabular-digits', spread});
        }
      }
    }
  }

  return {status: findings.length ? 'fail' : 'pass', findings, summary};
}

// Verify coincident/overlapping data marks keep exact encoded coordinates while every entity stays selectable via pointer & keyboard.
export function inspectCoincidentMarks({marks, companion, keyAttr = 'data-entity', dataXAttr = 'data-x', dataYAttr = 'data-y', tolerancePx = 3} = {}) {
  if (typeof marks !== 'string' || !marks.trim())
    throw new TypeError('Provide a marks selector.');

  const nodes = [...document.querySelectorAll(marks)];
  const findings = [];
  if (!nodes.length) {
    findings.push({selector: marks, status: 'missing'});
    return {status: 'fail', findings, coincidentGroups: []};
  }

  const isFocusable = el => {
    if (!el || el.disabled || el.getAttribute?.('aria-hidden') === 'true') return false;
    const tag = el.tagName?.toUpperCase?.();
    if (tag === 'BUTTON' || tag === 'A' || tag === 'SELECT' || tag === 'INPUT') return true;
    const ti = el.getAttribute?.('tabindex');
    return ti !== null && ti !== undefined && Number(ti) >= 0;
  };
  const visibleBox = el => {
    const b = el?.getBoundingClientRect?.();
    const st = el ? getComputedStyle(el) : null;
    if (!b || !(b.width > 0 && b.height > 0) || st?.visibility === 'hidden' || st?.display === 'none') return null;
    return b;
  };
  const hitVisible = el => {
    const b = visibleBox(el);
    if (!b) return false;
    if (typeof document.elementFromPoint !== 'function') return true;
    const hit = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2);
    return !!hit && (hit === el || el.contains?.(hit));
  };

  const items = nodes.map((node, index) => {
    const box = visibleBox(node);
    if (!box) {
      findings.push({index, key: node.getAttribute?.(keyAttr) ?? null, status: 'not-measurable'});
      return null;
    }
    const key = node.getAttribute?.(keyAttr);
    const dx = node.getAttribute?.(dataXAttr);
    const dy = node.getAttribute?.(dataYAttr);
    const cx = Number(node.getAttribute?.('cx'));
    const cy = Number(node.getAttribute?.('cy'));
    const plotX = Number.isFinite(cx) ? cx : box.left + box.width / 2;
    const plotY = Number.isFinite(cy) ? cy : box.top + box.height / 2;
    return {
      node, index, key,
      dataKey: dx !== null && dy !== null ? `${dx}|${dy}` : null,
      plotX, plotY,
      screenX: box.left + box.width / 2,
      screenY: box.top + box.height / 2,
    };
  }).filter(Boolean);

  // Guard against faking separation by jittering marks that share identical data coordinates.
  const byData = new Map();
  for (const item of items) {
    if (!item.dataKey) continue;
    if (!byData.has(item.dataKey)) byData.set(item.dataKey, []);
    byData.get(item.dataKey).push(item);
  }
  for (const [dataKey, group] of byData.entries()) {
    if (group.length < 2) continue;
    const base = group[0];
    for (const item of group.slice(1)) {
      if (Math.hypot(item.plotX - base.plotX, item.plotY - base.plotY) > 0.5) {
        findings.push({key: item.key, dataKey, status: 'displaced-coordinates'});
      }
    }
  }

  // Group coincident screen-space points and check every entity has pointer + keyboard reachability.
  const visited = new Set();
  const coincidentGroups = [];
  for (let i = 0; i < items.length; i++) {
    if (visited.has(i)) continue;
    const group = [items[i]];
    visited.add(i);
    for (let j = i + 1; j < items.length; j++) {
      if (visited.has(j)) continue;
      if (Math.hypot(items[j].screenX - items[i].screenX, items[j].screenY - items[i].screenY) <= tolerancePx) {
        group.push(items[j]);
        visited.add(j);
      }
    }
    if (group.length > 1) {
      coincidentGroups.push(group.map(x => x.key ?? `#${x.index}`));
    }
    for (const item of group) {
      const companions = companion && item.key
        ? [...document.querySelectorAll(companion)].filter(c => c.getAttribute?.(keyAttr) === item.key)
        : [];
      const selfHit = hitVisible(item.node);
      const compHit = companions.some(hitVisible);
      if (!selfHit && !compHit) {
        findings.push({key: item.key ?? `#${item.index}`, status: 'occluded-mark'});
      }
      const selfFocus = isFocusable(item.node);
      const compFocus = companions.some(isFocusable);
      if (!selfFocus && !compFocus) {
        findings.push({key: item.key ?? `#${item.index}`, status: 'not-keyboard-focusable'});
      }
    }
  }

  return {status: findings.length ? 'fail' : 'pass', findings, coincidentGroups};
}

export function inspectWallboardHierarchy(options = {}) {
  const {
    focal,
    supports = [],
    minFocalAreaRatio = 1.35,
    heroFigure = null,
    wallTitle = null,
    minHeroScaleRatio = 1.45,
  } = options;
  const findings = [];
  const focalEl = focal ? document.querySelector(focal) : null;
  if (!focalEl) {
    return {status: 'fail', findings: [{selector: focal, status: 'missing-focal'}], summary: {}};
  }
  const areaOf = el => {
    const b = el?.getBoundingClientRect?.();
    return b && b.width > 0 && b.height > 0 ? b.width * b.height : 0;
  };
  const surfaceSig = el => {
    const st = getComputedStyle(el);
    const hasBgImg = !!(st.backgroundImage && st.backgroundImage !== 'none');
    const hasShadow = !!(st.boxShadow && st.boxShadow !== 'none');
    return [
      st.backgroundColor || '',
      hasBgImg ? 'bgimg' : 'solid',
      st.borderTopWidth || '0px',
      st.borderTopStyle || 'none',
      st.borderTopColor || '',
      st.borderLeftWidth || '0px',
      st.borderLeftStyle || 'none',
      hasShadow ? 'shadow' : 'flat',
      st.borderRadius || '0px',
    ].join('|');
  };

  const focalArea = areaOf(focalEl);
  const focalSig = surfaceSig(focalEl);
  const supportEntries = [];
  for (const sel of supports) {
    const el = document.querySelector(sel);
    if (!el) {
      findings.push({selector: sel, status: 'missing-support'});
      continue;
    }
    supportEntries.push({selector: sel, el, area: areaOf(el), sig: surfaceSig(el)});
  }

  const maxSupportArea = supportEntries.reduce((m, s) => Math.max(m, s.area), 0);
  const areaRatio = maxSupportArea > 0 ? +(focalArea / maxSupportArea).toFixed(2) : null;
  if (areaRatio !== null && areaRatio < minFocalAreaRatio) {
    findings.push({status: 'weak-focal-dominance', focalArea: Math.round(focalArea), maxSupportArea: Math.round(maxSupportArea), ratio: areaRatio, minimum: minFocalAreaRatio});
  }

  if (supportEntries.some(s => s.sig === focalSig)) {
    findings.push({status: 'focal-matches-support-chrome', focal, matching: supportEntries.filter(s => s.sig === focalSig).map(s => s.selector)});
  }

  const distinctSupportSurfaces = new Set(supportEntries.map(s => s.sig)).size;
  if (supportEntries.length >= 3 && distinctSupportSurfaces <= 1) {
    findings.push({status: 'uniform-support-cards', supportCount: supportEntries.length, distinctSurfaces: distinctSupportSurfaces});
  }

  let heroScaleRatio = null;
  if (heroFigure && wallTitle) {
    const hEl = document.querySelector(heroFigure);
    const wEl = document.querySelector(wallTitle);
    if (hEl && wEl) {
      const hSize = parseFloat(getComputedStyle(hEl).fontSize) || 0;
      const wSize = parseFloat(getComputedStyle(wEl).fontSize) || 0;
      if (hSize > 0 && wSize > 0) {
        heroScaleRatio = +(hSize / wSize).toFixed(2);
        if (heroScaleRatio < minHeroScaleRatio) {
          findings.push({status: 'timid-hero-scale', heroSize: hSize, titleSize: wSize, ratio: heroScaleRatio, minimum: minHeroScaleRatio});
        }
      }
    }
  }

  return {
    status: findings.length ? 'fail' : 'pass',
    findings,
    summary: {focalArea: Math.round(focalArea), maxSupportArea: Math.round(maxSupportArea), areaRatio, distinctSupportSurfaces, heroScaleRatio},
  };
}

export function inspectWallboardDensity(options = {}) {
  const {
    containers = [],
    maxGapPx = 44,
    maxEdgeVoidPx = 44,
    minFillRatio = 0.78,
  } = options;
  const findings = [];
  const summary = [];

  for (const spec of containers) {
    const entry = typeof spec === 'string' ? {selector: spec} : spec;
    const sel = entry.selector;
    const limitGap = entry.maxGapPx ?? maxGapPx;
    const limitEdge = entry.maxEdgeVoidPx ?? maxEdgeVoidPx;
    const limitFill = entry.minFillRatio ?? minFillRatio;
    const el = sel ? document.querySelector(sel) : null;
    if (!el) {
      findings.push({selector: sel, status: 'missing-container'});
      continue;
    }
    const rect = el.getBoundingClientRect();
    const st = getComputedStyle(el);
    const padTop = parseFloat(st.paddingTop) || 0;
    const padBottom = parseFloat(st.paddingBottom) || 0;
    const usableTop = rect.top + padTop;
    const usableBottom = rect.bottom - padBottom;
    const usableH = Math.max(1, usableBottom - usableTop);

    let kids = [];
    if (Array.isArray(entry.children) && entry.children.length) {
      for (const csel of entry.children) {
        const found = el.querySelectorAll ? [...el.querySelectorAll(csel)] : [];
        kids.push(...found);
      }
    } else {
      const unwrap = (parent, depth = 0) => {
        const direct = [...(parent.children || [])].filter(k => {
          if (k.getAttribute?.('aria-hidden') === 'true') return false;
          const ks = getComputedStyle(k);
          if (ks.display === 'none' || ks.visibility === 'hidden' || ks.position === 'absolute' || ks.position === 'fixed') return false;
          const kb = k.getBoundingClientRect();
          return kb.width > 0 && kb.height > 0;
        });
        const out = [];
        for (const k of direct) {
          const kb = k.getBoundingClientRect();
          const tag = (k.tagName || '').toUpperCase();
          const isContainerTag = tag === 'DIV' || tag === 'SECTION' || tag === 'MAIN' || tag === 'ASIDE';
          const innerCount = k.children ? k.children.length : 0;
          if (depth < 2 && isContainerTag && innerCount >= 2 && kb.height > usableH * 0.55) {
            const inner = unwrap(k, depth + 1);
            if (inner.length >= 2) {
              out.push(...inner);
              continue;
            }
          }
          out.push(k);
        }
        return out;
      };
      kids = unwrap(el, 0);
    }

    const boxes = [];
    for (const k of kids) {
      if (k.getAttribute?.('aria-hidden') === 'true') continue;
      const ks = getComputedStyle(k);
      if (ks.display === 'none' || ks.visibility === 'hidden') continue;
      if (ks.position === 'absolute' || ks.position === 'fixed') continue;
      const kb = k.getBoundingClientRect();
      if (!(kb.width > 0 && kb.height > 0)) continue;
      const label = k.id ? `#${k.id}` : (k.className && typeof k.className === 'string' ? `.${k.className.trim().split(/\s+/)[0]}` : k.tagName?.toLowerCase() || 'child');
      boxes.push({top: kb.top, bottom: kb.bottom, label});
    }

    if (!boxes.length) {
      findings.push({selector: sel, status: 'empty-container'});
      continue;
    }

    boxes.sort((a, b) => a.top - b.top);
    const intervals = [];
    for (const b of boxes) {
      const prev = intervals[intervals.length - 1];
      if (!prev || b.top > prev.bottom) {
        intervals.push({top: b.top, bottom: b.bottom, startLabel: b.label, endLabel: b.label});
      } else if (b.bottom > prev.bottom) {
        prev.bottom = b.bottom;
        prev.endLabel = b.label;
      }
    }

    const topVoid = Math.max(0, intervals[0].top - usableTop);
    const bottomVoid = Math.max(0, usableBottom - intervals[intervals.length - 1].bottom);
    let maxInternalVoid = 0;
    for (let i = 1; i < intervals.length; i++) {
      const gap = intervals[i].top - intervals[i - 1].bottom;
      if (gap > maxInternalVoid) maxInternalVoid = gap;
      if (gap > limitGap) {
        findings.push({
          selector: sel,
          status: 'excessive-internal-void',
          gapPx: Math.round(gap),
          maxPx: limitGap,
          between: [intervals[i - 1].endLabel, intervals[i].startLabel],
        });
      }
    }
    if (topVoid > limitEdge) {
      findings.push({selector: sel, status: 'excessive-top-void', gapPx: Math.round(topVoid), maxPx: limitEdge});
    }
    if (bottomVoid > limitEdge) {
      findings.push({selector: sel, status: 'excessive-bottom-void', gapPx: Math.round(bottomVoid), maxPx: limitEdge});
    }

    const occupiedH = intervals.reduce((sum, iv) => sum + Math.max(0, iv.bottom - iv.top), 0);
    const fillRatio = +(occupiedH / usableH).toFixed(2);
    if (fillRatio < limitFill) {
      findings.push({selector: sel, status: 'underfilled-column', fillRatio, minimum: limitFill});
    }

    summary.push({
      selector: sel,
      usableHeight: Math.round(usableH),
      fillRatio,
      topVoidPx: Math.round(topVoid),
      maxInternalVoidPx: Math.round(maxInternalVoid),
      bottomVoidPx: Math.round(bottomVoid),
    });
  }

  return {status: findings.length ? 'fail' : 'pass', findings, containers: summary};
}
