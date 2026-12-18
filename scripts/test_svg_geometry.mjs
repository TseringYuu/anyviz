import assert from 'node:assert/strict';
import {
  inspectSvgGeometry,
  inspectOrnamentLanes,
  inspectWallboardFit,
  inspectWallboardTypography,
  inspectCoincidentMarks,
  inspectWallboardHierarchy,
  inspectWallboardDensity,
} from '../skills/anyviz/scripts/check_svg_geometry.mjs';
let matrix, visible = true;
globalThis.document = {querySelectorAll: s => s === '.mark' ? [{
  getScreenCTM: () => matrix, getBoundingClientRect: () => ({width: visible ? 50 : 0, height: 50}),
}] : []};
globalThis.getComputedStyle = () => ({visibility:'visible'});
function status(a,b,c,d) {
  matrix = {a,b,c,d};
  return inspectSvgGeometry({selectors:['.mark']})[0].status;
}
assert.equal(status(0,0.25,-0.25,0),'pass'); // uniform shrink + rotation
assert.equal(status(1,0,0,1),'pass');
assert.equal(status(1,0,0,.6),'distorted');
assert.equal(status(1,0,.6,.8),'distorted'); // equal lengths, nonorthogonal
assert.equal(status(0,0,0,1),'not-measurable');
visible = false;
assert.equal(status(1,0,0,1),'not-measurable');
assert.equal(inspectSvgGeometry({selectors:['.missing']})[0].status,'missing');
assert.throws(() => inspectSvgGeometry({selectors:[]}),TypeError);
console.log('SVG geometry regression checks passed');

const laneStyle = {visibility:'visible', overflowX:'hidden', overflowY:'clip', pointerEvents:'none'};
function node(left, top, right, bottom, style = laneStyle, hidden = 'true') {
  return {box:{left,top,right,bottom}, style,
    getBoundingClientRect() { return this.box; }, getAttribute: () => hidden};
}
const a = node(0, 0, 20, 10);
const b = node(0, 10, 20, 20);
const label = node(20, 0, 50, 20, {visibility:'visible'});
const scene = {'.edge':[a,b], '.duplicate':[a], '.title':[label]};
globalThis.document = {querySelectorAll: s => scene[s] ?? []};
globalThis.getComputedStyle = e => e.style;
const request = {lanes:['.edge','.duplicate'], protected:['.title']};
assert.equal(inspectOrnamentLanes(request).status, 'pass'); // adjacent rectangles and duplicated selector
label.box.left = 19.9;
assert.equal(inspectOrnamentLanes(request).findings.filter(x => x.status === 'overlap' && x.other.role === 'protected').length, 2);
label.box.left = 20;
b.box.top = 9.5;
assert.equal(inspectOrnamentLanes(request).findings.some(x => x.status === 'overlap' && x.other.role === 'lane'), true);
b.box.top = 10;
b.style = {...laneStyle, overflowY:'visible', pointerEvents:'auto'};
assert.deepEqual(inspectOrnamentLanes(request).findings.map(x => x.status), ['unclipped','not-decorative-wrapper']);
b.style = laneStyle;
assert.equal(inspectOrnamentLanes({...request,protected:['.absent']}).findings[0].status, 'missing');
b.box.bottom = b.box.top;
assert.equal(inspectOrnamentLanes(request).findings[0].status, 'not-measurable');
assert.throws(() => inspectOrnamentLanes({lanes:[],protected:['.title']}), TypeError);
console.log('Ornament lane regression checks passed');

function fitNode(left,top,right,bottom) {
  return {box:{left,top,right,bottom}, getBoundingClientRect(){return this.box;}};
}
const wall = fitNode(0,0,240,160), block = fitNode(30,35,230,150);
const count = fitNode(45,40,110,68), rate = fitNode(140,40,200,68);
count.fragments = [count.box]; rate.fragments = [rate.box];
const rows = [fitNode(35,74,226,105),fitNode(35,105,226,149)];
const table = {'.count':[count],'.rate':[rate],'.row':rows};
block.querySelectorAll = q => table[q] ?? [];
globalThis.document = {
  fonts: {status:'loaded'},
  querySelectorAll: q => q === '.wall' ? [wall] : q === '.block' ? [block] : [],
  createRange: () => ({ selectNodeContents(n) {this.n=n;}, getClientRects(){return this.n.fragments;} }),
};
globalThis.getComputedStyle = () => ({visibility:'visible'});
const fitRequest = {frame:'.wall', blocks:[{scope:'.block',readouts:[['.count','.rate']],rows:{selector:'.row',expected:2}}]};
const fit = () => inspectWallboardFit(fitRequest);
assert.equal(fit().status,'pass');
rate.fragments.push({left:140,top:69,right:195,bottom:85});
assert.equal(fit().findings.some(x=>x.status === 'wrapped-token'),true);
rate.fragments.pop();
rate.box.top += 32; rate.box.bottom += 32;
assert.equal(fit().findings.some(x=>x.status === 'split-fields'),true);
rate.box.top -= 32; rate.box.bottom -= 32;
rate.box.right = 231;
assert.equal(fit().findings.some(x=>x.status === 'clipped' && x.role === 'readout'),true);
rate.box.right = 200;
rows[1].box.bottom = 151;
assert.equal(fit().findings.some(x=>x.status === 'clipped' && x.role === 'row'),true);
rows[1].box.bottom = 149;
wall.box.bottom = 140;
assert.equal(fit().findings.some(x=>x.status === 'clipped' && x.role === 'row'),true);
wall.box.bottom = 160;
assert.equal(inspectWallboardFit({...fitRequest,forbidden:[{left:90,top:33,right:98,bottom:70}]}).findings.some(x=>x.status === 'obstructed'),true);
rows.pop();
assert.equal(fit().findings[0].status,'row-count');
globalThis.document.fonts.status = 'loading';
assert.equal(fit().findings[0].status,'fonts-not-ready');
assert.throws(()=>inspectWallboardFit({frame:'.wall',blocks:[]}),TypeError);
console.log('Wallboard font readiness, number grouping and row-fit checks passed');

// A nominal padding declaration cannot make the final row clear the frame.
const interior = {surface:'.block',content:['.count','.rate','.row'],
  minimum:{top:4,right:4,bottom:8,left:4}};
const interiorRequest = {frame:'.wall',blocks:[{scope:'.block',interior}]};
globalThis.document.fonts.status = 'loaded';
rows.push(fitNode(35,105,226,149));
assert.equal(inspectWallboardFit(interiorRequest).insets[0].actual.bottom,1);
assert.deepEqual(inspectWallboardFit(interiorRequest).findings,[{
  surface:'.block',edge:'bottom',status:'interior-inset',actual:1,minimum:8
}]);
rows[1].box.bottom = 142;
assert.equal(inspectWallboardFit(interiorRequest).status,'pass');
rows[1].box.top = 37;
rows[1].box.left = 31;
assert.deepEqual(inspectWallboardFit(interiorRequest).findings.map(x=>x.edge),['top','left']);
assert.throws(()=>inspectWallboardFit({frame:'.wall',blocks:[
  {scope:'.block',interior:{...interior,minimum:{...interior.minimum,bottom:-1}}}
]}),TypeError);
console.log('Wallboard occupied interior and optical inset checks passed');

// Tight-leading wrapped readout & hidden intermediate overflow container must both fail.
const tightA = {left:140,top:40,right:200,bottom:60,height:20};
const tightB = {left:140,top:58,right:190,bottom:78,height:20};
rate.fragments = [tightA, tightB];
assert.equal(fit().findings.some(x=>x.status==='wrapped-token'), true);
rate.fragments = [rate.box];
const innerScroll = fitNode(30,70,230,130);
innerScroll.style = {visibility:'visible',overflowY:'hidden',overflowX:'visible'};
rows[1].parentElement = innerScroll;
innerScroll.parentElement = block;
globalThis.getComputedStyle = el => el.style ?? {visibility:'visible',overflowX:'visible',overflowY:'visible'};
assert.equal(fit().findings.some(x=>x.status==='clipped-by-ancestor' && x.role==='row'), true);
rows[1].parentElement = null;
rows[1].clientHeight = 30; rows[1].scrollHeight = 52;
assert.equal(fit().findings.some(x=>x.status==='overflowing' && x.role==='row'), true);
delete rows[1].clientHeight; delete rows[1].scrollHeight;
console.log('Wallboard tight-wrap and hidden-ancestor clipping checks passed');

// Typography role hierarchy and 0-9 tabular advance checks.
const typoNodes = {
  '.wall-title': [{style:{fontSize:'42px',fontWeight:'700',lineHeight:'1.1',fontFamily:'Display'},textContent:'主墙标题'}],
  '.focal-title': [{style:{fontSize:'28px',fontWeight:'700',lineHeight:'1.2',fontFamily:'Display'},textContent:'焦点标题'}],
  '.support-title': [{style:{fontSize:'28px',fontWeight:'700',lineHeight:'1.2',fontFamily:'Display'},textContent:'辅助标题'}],
  '.chart-label': [{style:{fontSize:'8px',fontWeight:'400',lineHeight:'1.3',fontFamily:'Body'},textContent:'标签'}],
  '.hero-num': [{style:{fontSize:'56px',fontWeight:'700',lineHeight:'1',fontFamily:'Mono'},textContent:'+31.3',clientWidth:140,scrollWidth:140}],
};
globalThis.document = {
  fonts:{status:'loaded'},
  querySelectorAll: q => typoNodes[q] ?? [],
};
globalThis.getComputedStyle = n => n.style;
let digitWidths = [20,20,20,20,20,20,20,20,20,20];
const typoRes = inspectWallboardTypography({
  roles:{wallTitle:'.wall-title',focalTitle:'.focal-title',supportTitle:'.support-title',label:'.chart-label'},
  tabular:['.hero-num'],
  measureDigits: () => digitWidths,
});
assert.equal(typoRes.findings.some(x=>x.status==='indistinct-title-hierarchy'), true);
assert.equal(typoRes.findings.some(x=>x.status==='below-min-size'), true);
typoNodes['.support-title'][0].style.fontSize = '20px';
typoNodes['.chart-label'][0].style.fontSize = '12px';
digitWidths = [20,14,20,20,20,20,20,20,20,20];
assert.equal(inspectWallboardTypography({
  roles:{wallTitle:'.wall-title',focalTitle:'.focal-title',supportTitle:'.support-title',label:'.chart-label'},
  tabular:['.hero-num'],
  measureDigits: () => digitWidths,
}).findings.some(x=>x.status==='non-tabular-digits'), true);
digitWidths = [20,20,20,20,20,20,20,20,20,20];
assert.equal(inspectWallboardTypography({
  roles:{wallTitle:'.wall-title',focalTitle:'.focal-title',supportTitle:'.support-title',label:'.chart-label'},
  tabular:['.hero-num'],
  measureDigits: () => digitWidths,
}).status, 'pass');
console.log('Wallboard typography hierarchy and tabular digit checks passed');

// Coincident overlapping marks at (20%,30%) and (30%,20%) without faked coordinate jitter.
function markNode(app, dx, dy, cx, cy, tabindex = null, tagName = 'circle') {
  const attrs = {'data-app':app,'data-x':dx,'data-y':dy,cx:String(cx),cy:String(cy)};
  if (tabindex !== null) attrs.tabindex = String(tabindex);
  return {
    tagName,
    attrs,
    box:{left:cx-8,top:cy-8,right:cx+8,bottom:cy+8,width:16,height:16},
    getAttribute(k){return this.attrs[k] ?? null;},
    getBoundingClientRect(){return this.box;},
    contains(x){return x===this;},
  };
}
const m1 = markNode('app-a','20','30',200,300);
const m2 = markNode('app-b','20','30',200,300);
const m3 = markNode('app-c','30','20',300,200);
const m4 = markNode('app-d','30','20',300,200);
const companions = [
  {tagName:'BUTTON',attrs:{'data-app':'app-a'},box:{left:10,top:10,right:120,bottom:54,width:110,height:44},getAttribute(k){return this.attrs[k]??null;},getBoundingClientRect(){return this.box;},contains(x){return x===this;}},
  {tagName:'BUTTON',attrs:{'data-app':'app-b'},box:{left:10,top:60,right:120,bottom:104,width:110,height:44},getAttribute(k){return this.attrs[k]??null;},getBoundingClientRect(){return this.box;},contains(x){return x===this;}},
  {tagName:'BUTTON',attrs:{'data-app':'app-c'},box:{left:10,top:110,right:120,bottom:154,width:110,height:44},getAttribute(k){return this.attrs[k]??null;},getBoundingClientRect(){return this.box;},contains(x){return x===this;}},
  {tagName:'BUTTON',attrs:{'data-app':'app-d'},box:{left:10,top:160,right:120,bottom:204,width:110,height:44},getAttribute(k){return this.attrs[k]??null;},getBoundingClientRect(){return this.box;},contains(x){return x===this;}},
];
const allInteractive = [m1, m2, m3, m4, ...companions];
globalThis.document = {
  querySelectorAll: q => q === '.dot' ? [m1,m2,m3,m4] : q === '.pick' ? companions : [],
  elementFromPoint: (x, y) => [...allInteractive].reverse().find(n => x >= n.box.left && x <= n.box.right && y >= n.box.top && y <= n.box.bottom) ?? null,
};
globalThis.getComputedStyle = () => ({visibility:'visible',display:'block'});
// Without companions, lower coincident dots fail both pointer hit and keyboard focus.
const naiveOverlap = inspectCoincidentMarks({marks:'.dot',keyAttr:'data-app'});
assert.equal(naiveOverlap.status, 'fail');
assert.equal(naiveOverlap.coincidentGroups.length, 2);
assert.equal(naiveOverlap.findings.some(f => f.key === 'app-a' && f.status === 'occluded-mark'), true);
assert.equal(naiveOverlap.findings.some(f => f.key === 'app-a' && f.status === 'not-keyboard-focusable'), true);
// Moving m2 coordinates to fake separation must fail displaced-coordinates.
m2.attrs.cx = '212'; m2.box.left = 204; m2.box.right = 220;
assert.equal(inspectCoincidentMarks({marks:'.dot',companion:'.pick',keyAttr:'data-app'}).findings.some(f => f.status === 'displaced-coordinates'), true);
m2.attrs.cx = '200'; m2.box.left = 192; m2.box.right = 208;
// With exact coordinates preserved + unobstructed keyboard/pointer companion buttons, coincident marks pass.
const resolvedOverlap = inspectCoincidentMarks({marks:'.dot',companion:'.pick',keyAttr:'data-app'});
assert.equal(resolvedOverlap.status, 'pass');
assert.deepEqual(resolvedOverlap.coincidentGroups, [['app-a','app-b'],['app-c','app-d']]);
console.log('Wallboard coincident mark accessibility and non-jitter checks passed');

// 7. Wallboard hierarchy & anti-uniform-card-wall check.
const mkPanel = (w, h, style) => ({
  getBoundingClientRect: () => ({left: 0, top: 0, width: w, height: h, right: w, bottom: h}),
  __style: {
    backgroundColor: 'rgb(15, 27, 43)',
    backgroundImage: 'none',
    borderTopWidth: '1px',
    borderTopStyle: 'solid',
    borderTopColor: 'rgb(39, 64, 87)',
    borderLeftWidth: '1px',
    borderLeftStyle: 'solid',
    boxShadow: 'none',
    borderRadius: '0px',
    fontSize: '16px',
    ...style,
  },
});
const uniformPanels = {
  '#focal': mkPanel(600, 500, {}),
  '#s1': mkPanel(550, 500, {}),
  '#s2': mkPanel(550, 500, {}),
  '#s3': mkPanel(550, 500, {}),
  '#hero': mkPanel(120, 40, {fontSize: '42px'}),
  '#title': mkPanel(240, 36, {fontSize: '36px'}),
};
globalThis.document = {querySelector: sel => uniformPanels[sel] ?? null};
globalThis.getComputedStyle = el => el.__style;
const badHier = inspectWallboardHierarchy({
  focal: '#focal',
  supports: ['#s1', '#s2', '#s3'],
  heroFigure: '#hero',
  wallTitle: '#title',
});
assert.equal(badHier.status, 'fail');
assert.equal(badHier.findings.some(f => f.status === 'weak-focal-dominance'), true);
assert.equal(badHier.findings.some(f => f.status === 'focal-matches-support-chrome'), true);
assert.equal(badHier.findings.some(f => f.status === 'uniform-support-cards'), true);
assert.equal(badHier.findings.some(f => f.status === 'timid-hero-scale'), true);

const craftedPanels = {
  '#focal': mkPanel(1100, 880, {backgroundImage: 'radial-gradient(#17324f, #091321)', boxShadow: '0 20px 50px rgba(0,0,0,0.6)'}),
  '#s1': mkPanel(680, 340, {backgroundColor: 'transparent', borderTopWidth: '2px', borderLeftWidth: '0px', borderLeftStyle: 'none'}),
  '#s2': mkPanel(680, 260, {backgroundColor: 'rgb(9, 17, 29)', boxShadow: 'inset 0 2px 12px rgba(0,0,0,0.5)'}),
  '#s3': mkPanel(330, 240, {backgroundColor: 'rgba(15, 27, 43, 0.72)'}),
  '#hero': mkPanel(220, 90, {fontSize: '82px'}),
  '#title': mkPanel(260, 40, {fontSize: '38px'}),
};
globalThis.document = {querySelector: sel => craftedPanels[sel] ?? null};
const goodHier = inspectWallboardHierarchy({
  focal: '#focal',
  supports: ['#s1', '#s2', '#s3'],
  heroFigure: '#hero',
  wallTitle: '#title',
});
assert.equal(goodHier.status, 'pass', JSON.stringify(goodHier));
console.log('Wallboard hierarchy and anti-uniform-card-wall checks passed');

// 8. Wallboard vertical density / anti-dead-void check.
const mkChild = (id, top, height) => ({
  id,
  tagName: 'DIV',
  getAttribute: () => null,
  getBoundingClientRect: () => ({left: 0, top, width: 320, height, right: 320, bottom: top + height}),
  __style: {display: 'block', visibility: 'visible', position: 'static'},
});
const sparseCol = {
  getBoundingClientRect: () => ({left: 0, top: 0, width: 360, height: 800, right: 360, bottom: 800}),
  __style: {paddingTop: '16px', paddingBottom: '16px'},
  children: [mkChild('hdr', 16, 40), mkChild('list', 130, 260), mkChild('sub', 490, 200)],
};
const packedCol = {
  getBoundingClientRect: () => ({left: 0, top: 0, width: 360, height: 800, right: 360, bottom: 800}),
  __style: {paddingTop: '16px', paddingBottom: '16px'},
  children: [mkChild('hdr', 16, 44), mkChild('list', 76, 400), mkChild('sub', 496, 280)],
};
globalThis.document = {querySelector: sel => sel === '#sparse' ? sparseCol : sel === '#packed' ? packedCol : null};
globalThis.getComputedStyle = el => el.__style;
const badDensity = inspectWallboardDensity({containers: ['#sparse']});
assert.equal(badDensity.status, 'fail');
assert.equal(badDensity.findings.some(f => f.status === 'excessive-internal-void'), true);
assert.equal(badDensity.findings.some(f => f.status === 'excessive-bottom-void'), true);
assert.equal(badDensity.findings.some(f => f.status === 'underfilled-column'), true);
const goodDensity = inspectWallboardDensity({containers: ['#packed']});
assert.equal(goodDensity.status, 'pass', JSON.stringify(goodDensity));
console.log('Wallboard vertical density and anti-dead-void checks passed');
