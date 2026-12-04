#!/usr/bin/env python3
"""Check optional AnyViz design receipts; not a visual judgment."""
import argparse
from decimal import Decimal
import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import struct
import sys
import zlib

# Explicit supported locale families; expand as actual localized recipes require.
LANGUAGES = frozenset("ar cs da de el en es fi fr he hi hu id it ja ko ms nl no pl pt ro ru sv th tr uk vi zh".split())
REGIONS = frozenset("AE AR AT AU BE BR CA CH CL CN CO CZ DE DK EG ES FI FR GB GR HK HU ID IE IL IN IT JP KR MA MX MY NL NO NZ PE PH PL PT RO RU SA SE SG TH TR TW UA US VN ZA 419 001".split())


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def fields(obj, required, optional=()):
    need(isinstance(obj, dict), f"expected object with {', '.join(required)}")
    need(set(required) <= obj.keys(), f"missing {', '.join(sorted(set(required)-obj.keys()))}")
    need(obj.keys() <= set(required) | set(optional), f"unrecognized fields: {', '.join(sorted(obj.keys()-set(required)-set(optional)))}")


def words(s):
    need(isinstance(s, str) and any(c.isalnum() for c in s), 'expected specific nonempty text')
    return ' '.join(re.findall(r'[^\W_]+', s.casefold()))


def array(items, minimum=1):
    need(isinstance(items, list) and len(items) >= minimum, f'expected at least {minimum} list entries')
    return items


def ident(s):
    need(isinstance(s, str) and re.fullmatch(r'[a-z0-9][a-z0-9_-]*', s), 'expected lowercase identifier')
    return s


def locale(s):
    m = re.fullmatch(r'([a-z]{2})(?:-(Hans|Hant|Latn|Arab|Cyrl))?(?:-([A-Z]{2}|[0-9]{3}))?', s or '') if isinstance(s, str) else None
    need(m and m[1] in LANGUAGES and (not m[3] or m[3] in REGIONS), 'unsupported locale')


def relative_png(path):
    need(isinstance(path, str) and path.lower().endswith('.png') and not re.search(r'[\\:\x00-\x1f]', path), 'expected safe relative PNG path')
    p = PurePosixPath(path)
    need(not p.is_absolute() and not PureWindowsPath(path).drive and '..' not in p.parts, 'path must stay under evidence root')
    return p


def png(path, root, size, expected):
    actual = (root / relative_png(path)).resolve(strict=True)
    need(root in actual.parents and actual.is_file(), 'PNG must be a regular file within evidence root')
    with actual.open('rb') as stream:
        header = stream.read(33)
        need(len(header) == 33 and header[:16] == b'\x89PNG\r\n\x1a\n\0\0\0\rIHDR', 'invalid PNG signature/IHDR')
        need(zlib.crc32(header[12:29]) == struct.unpack('!I', header[29:33])[0], 'invalid IHDR CRC')
        need(struct.unpack('!II', header[16:24]) == size, f'PNG dimensions do not match {size[0]}×{size[1]} device pixels')
        stream.seek(-12, 2)
        need(stream.tell() >= 45 and stream.read(12) == b'\0\0\0\0IEND\xaeB\x60\x82', 'PNG is truncated or lacks final IEND')
        if expected is not None:
            stream.seek(len(header))
            digest = hashlib.sha256(header)
            for block in iter(lambda: stream.read(65536), b''):
                digest.update(block)
            need(digest.hexdigest() == expected, 'PNG SHA-256 mismatch')


def check_wallboard(plan, concepts, chosen, mapped_fields):
    """Check the optional links between promises; evidence still needs a reader."""
    fields(plan, ('reference_concept','subject_concept','source_relation',
                  'lead_mapping','counterfactual','resting_readout'))
    pair = {ident(plan['reference_concept']), ident(plan['subject_concept'])}
    need(len(pair) == 2 and pair <= concepts, 'wallboard concepts must name two distinct plan concepts')
    need(chosen in pair, 'wallboard choice must use one of the compared concepts')
    words(plan['source_relation'])
    words(plan['lead_mapping'])
    need(plan['lead_mapping'] in mapped_fields, 'wallboard lead_mapping must exactly name a mapping field')
    example = plan['counterfactual']
    fields(example, ('input_change','expected_change','expected_invariant'))
    statements = {words(value) for value in example.values()}
    need(len(statements) == 3, 'counterfactual change, result and invariant must not repeat')
    words(plan['resting_readout'])


def check_wallboard_coverage(plan):
    """Check structure and references, not actual provenance, arithmetic or equivalence."""
    fields(plan, ('sources', 'inventory', 'judgments', 'links', 'field_omissions'),
           ('no_links_reason',))
    sources = set()
    for source in array(plan['sources']):
        fields(source, ('id', 'provenance', 'grain', 'window', 'limits'))
        name = ident(source['id'])
        need(name not in sources, 'duplicate coverage source')
        sources.add(name)
        for key in ('provenance', 'grain', 'window', 'limits'):
            words(source[key])
    inventory = set()
    for column in array(plan['inventory']):
        fields(column, ('id', 'source', 'role', 'definition'))
        name = ident(column['id'])
        need(name not in inventory, 'duplicate coverage field')
        need(ident(column['source']) in sources, 'coverage field uses an unknown source')
        words(column['role'])
        words(column['definition'])
        inventory.add(name)

    titles, used = set(), set()
    judgments, selected, redundant = set(), {}, {}
    for judgment in array(plan['judgments']):
        fields(judgment, ('id', 'question', 'fields', 'scope', 'basis', 'limit', 'disposition', 'reason'),
               ('covered_by', 'missing'))
        name, title = ident(judgment['id']), words(judgment['question'])
        need(name not in judgments and title not in titles, 'duplicate coverage judgment')
        judgments.add(name)
        titles.add(title)
        for key in ('scope', 'basis', 'limit', 'reason'):
            words(judgment[key])
        inputs = [ident(value) for value in array(judgment['fields'], 0)]
        need(len(set(inputs)) == len(inputs) and set(inputs) <= inventory,
             'judgment uses unknown or duplicated coverage fields')
        disposition = judgment['disposition']
        need(disposition in ('lead', 'support', 'deferred', 'redundant', 'unsupported'),
             'unknown coverage disposition')
        need(('missing' in judgment) == (disposition == 'unsupported'),
             'an unsupported judgment must state what evidence is missing')
        if disposition == 'unsupported':
            words(judgment['missing'])
        else:
            need(inputs, 'supported judgment must use inventory fields')
        need(('covered_by' in judgment) == (disposition == 'redundant'),
             'a redundant judgment must name the retained judgment that covers it')
        if disposition == 'redundant':
            redundant[name] = ident(judgment['covered_by'])
        if disposition in ('lead', 'support'):
            selected[name] = set(inputs)
            used.update(inputs)
    need(any(j['disposition'] == 'lead' for j in plan['judgments']), 'coverage needs a lead judgment')
    need(set(redundant.values()) <= selected.keys(), 'covered_by must name a retained judgment')

    omissions = set()
    for omission in array(plan['field_omissions'], 0):
        fields(omission, ('field', 'reason'))
        name = ident(omission['field'])
        need(name in inventory - used and name not in omissions,
             'field omission must name a known, unused field exactly once')
        words(omission['reason'])
        omissions.add(name)
    need(used | omissions == inventory, 'review every inventoried field: retain or explain its omission')

    links = array(plan['links'], 0)
    seen_links = set()
    for link in links:
        fields(link, ('from', 'to', 'keys', 'effect', 'invariant'))
        left, right = ident(link['from']), ident(link['to'])
        need(left != right and left in selected and right in selected,
             'coverage link must connect distinct retained judgments')
        keys = [ident(k) for k in array(link['keys'])]
        need(len(set(keys)) == len(keys) and set(keys) <= (selected[left] & selected[right]),
             'link keys must be shared by both judgments')
        signature = (left, right, frozenset(keys))
        need(signature not in seen_links, 'duplicate coverage link')
        seen_links.add(signature)
        need(words(link['effect']) != words(link['invariant']), 'link effect and invariant must differ')
    if len(selected) > 1 and not links:
        words(plan.get('no_links_reason'))
    else:
        need('no_links_reason' not in plan, 'no_links_reason only applies to unlinked retained judgments')


def check_wallboard_design(plan, viewports, mapped_fields, evidence, plan_only):
    """Check the visual plan and review claims, without evaluating aesthetics."""
    fields(plan, ('native_viewport', 'reading_conditions', 'direction', 'focal_zone',
                  'system', 'zones', 'treatments'), ('critique',))
    native = ident(plan['native_viewport'])
    need(native in viewports, 'wall design must name a declared native viewport')
    words(plan['reading_conditions'])
    words(plan['direction'])
    system = plan['system']
    fields(system, ('rhythm', 'typography', 'materials', 'color_roles'))
    for value in system.values():
        words(value)
    zones = set()
    for zone in array(plan['zones']):
        fields(zone, ('id', 'job', 'space', 'encoding', 'reason'))
        name = ident(zone['id'])
        need(name not in zones, 'duplicate wall design zone')
        zones.add(name)
        for key in ('job', 'space', 'encoding', 'reason'):
            words(zone[key])
    need(ident(plan['focal_zone']) in zones, 'wall focal zone must name a specified zone')

    for treatment in array(plan['treatments'], 0):
        fields(treatment, ('purpose', 'design', 'at_rest', 'reduced_motion'), ('mapping',))
        kind = treatment['purpose']
        need(kind in ('data', 'transition', 'atmosphere'), 'unknown visual treatment purpose')
        need(('mapping' in treatment) == (kind == 'data'),
             'only data treatments may name a mapping; they must name one')
        if kind == 'data':
            words(treatment['mapping'])
            need(treatment['mapping'] in mapped_fields, 'data treatment must use an exact mapping field')
        for key in ('design', 'at_rest', 'reduced_motion'):
            words(treatment[key])

    if 'critique' not in plan:
        need(plan_only, 'record a wall critique or explicitly mark it unverified')
        return
    critique = plan['critique']
    fields(critique, ('status',), ('silhouette', 'native_read', 'coherence', 'resting', 'decision', 'reason'))
    status = critique['status']
    need(status in ('observed', 'not-run', 'not-verified'), 'invalid wall critique status')
    if status == 'observed':
        notes = ('silhouette', 'native_read', 'coherence', 'resting', 'decision')
        fields(critique, ('status', *notes))
        need(evidence.get(native) == 'captured', 'observed wall critique requires native viewport capture')
        for key in notes:
            words(critique[key])
    else:
        fields(critique, ('status', 'reason'))
        words(critique['reason'])


def check_wallboard_craft(craft, root, design, plan_only, acceptance):
    """Link an authored module crop and its stripped counterpart without scoring style."""
    fields(craft, ('crop_size','titles','material','insets','copy','status'),
           ('solo_reason','captures'))
    size = craft['crop_size']
    need(isinstance(size, list) and len(size) == 2 and
         all(type(n) is int and 0 < n <= 100000 for n in size), 'invalid craft crop size')
    need(isinstance(design, dict), 'craft study needs wallboard design zones')
    zones = {ident(zone.get('id')) for zone in array(design.get('zones')) if isinstance(zone, dict)}
    focal = ident(design.get('focal_zone'))
    selected, shapes = set(), set()
    for item in array(craft['titles']):
        fields(item, ('zone','silhouette','glyphs'))
        zone, shape = ident(item['zone']), words(item['silhouette'])
        need(zone in zones and zone not in selected, 'craft title must name a distinct design zone')
        need(shape not in shapes, 'craft title silhouettes must distinguish roles')
        selected.add(zone)
        shapes.add(shape)
        words(item['glyphs'])
    need(focal in selected, 'craft study must include the focal zone')
    need(('solo_reason' in craft) == (len(selected) == 1),
         'single-role craft study requires a reason')
    if 'solo_reason' in craft:
        words(craft['solo_reason'])
    for key in ('material','insets','copy'):
        words(craft[key])
    status = craft['status']
    need(status in ('pass','fail','unverified'), 'unknown craft review status')
    if 'captures' in craft:
        captures = craft['captures']
        fields(captures, ('intended','stripped'))
        paths, hashes = set(), set()
        for image in captures.values():
            fields(image, ('path','sha256'))
            path, sha = relative_png(image['path']), image['sha256']
            need(isinstance(sha, str) and re.fullmatch('[a-f0-9]{64}', sha), 'craft PNG needs SHA-256')
            need(path not in paths and sha not in hashes, 'craft captures must be distinct')
            paths.add(path)
            hashes.add(sha)
            if not plan_only:
                png(image['path'], root, tuple(size), sha)
    if acceptance:
        need(status == 'pass' and 'captures' in craft,
             'wall acceptance requires observed craft and two comparable captures')


def check_wallboard_trial(trial, root, concepts, chosen, viewports, design, plan_only, acceptance):
    """Check comparative and review evidence, never the visual verdict itself."""
    fields(trial, ('mode', 'thesis', 'checks'), ('comparison', 'unchanged', 'craft'))
    mode = trial['mode']
    need(mode in ('composition', 'targeted'), 'unknown wall trial mode')
    thesis = trial['thesis']
    fields(thesis, ('task', 'relation', 'first_view', 'proof'))
    for value in thesis.values():
        words(value)

    if mode == 'composition':
        need('comparison' in trial and 'unchanged' not in trial, 'composition trial requires comparison')
        comparison = trial['comparison']
        fields(comparison, ('viewport', 'snapshot', 'prototypes'))
        viewport = ident(comparison['viewport'])
        need(viewport in viewports, 'prototype comparison requires one declared viewport')
        words(comparison['snapshot'])
        seen, mechanisms, paths, hashes = set(), set(), set(), set()
        for proto in array(comparison['prototypes'], 2):
            fields(proto, ('concept', 'mechanism', 'observed'), ('path', 'sha256'))
            name, mechanism = ident(proto['concept']), words(proto['mechanism'])
            need(name in concepts and name not in seen, 'prototype must name a distinct existing concept')
            need(mechanism not in mechanisms, 'prototype mechanisms must differ')
            seen.add(name)
            mechanisms.add(mechanism)
            words(proto['observed'])
            if 'path' in proto:
                path, sha = relative_png(proto['path']), proto.get('sha256')
                need(isinstance(sha, str) and re.fullmatch('[a-f0-9]{64}', sha), 'prototype PNG needs SHA-256')
                need(path not in paths and sha not in hashes, 'prototype captures must be distinct')
                paths.add(path)
                hashes.add(sha)
                if not plan_only:
                    png(proto['path'], root, viewports[viewport], sha)
            else:
                need('sha256' not in proto, 'prototype hash requires a PNG')
                need(not acceptance, 'wall acceptance requires a rendered capture for each prototype')
        need(chosen in seen, 'compare the chosen concept')
    else:
        need('unchanged' in trial and 'comparison' not in trial,
             'targeted trial requires unchanged focal path, without a new comparison')
        words(trial['unchanged'])

    if 'craft' in trial:
        check_wallboard_craft(trial['craft'], root, design, plan_only, acceptance)
    else:
        need(not acceptance or mode == 'targeted', 'new wall acceptance requires a craft study')

    checks = trial['checks']
    fields(checks, ('silhouette', 'evidence_path'), ('edge_cases',))
    silhouette = checks['silhouette']
    trace = checks['evidence_path']
    fields(silhouette, ('status', 'observed'))
    fields(trace, ('status', 'mode', 'step', 'observed', 'invariant'))
    need(trace['mode'] in ('selection', 'event', 'static'), 'unknown evidence path mode')
    for review in (silhouette, trace):
        need(review['status'] in ('pass', 'fail', 'unverified'), 'unknown wall check status')
        words(review['observed'])
        need(not acceptance or review['status'] == 'pass',
             'wall acceptance requires passing observed silhouette and evidence checks')
    if 'edge_cases' in checks:
        edge = checks['edge_cases']
        fields(edge, ('status', 'cases', 'observed'))
        need(edge['status'] in ('pass', 'fail', 'unverified'), 'unknown wall edge check status')
        for item in array(edge['cases']):
            ident(item)
        words(edge['observed'])
        need(not acceptance or edge['status'] == 'pass',
             'wall acceptance requires passing observed edge case checks')
    words(trace['step'])
    words(trace['invariant'])


def check(receipt, root, plan_only=False, wallboard_acceptance=False):
    need(not (plan_only and wallboard_acceptance), 'plan-only cannot mark wall acceptance')

    fields(receipt, ('reader','concepts','choice','mappings','locale','viewports'),
           ('evidence','revision','wallboard','wallboard_coverage','wallboard_design','wallboard_trial'))
    reader = receipt['reader']
    fields(reader, ('decision','grain','limits'))
    for value in reader.values():
        words(value)
    seen, principles, structures = set(), set(), set()
    trial = receipt.get('wallboard_trial')
    targeted = isinstance(trial, dict) and trial.get('mode') == 'targeted'
    for concept in array(receipt['concepts'], 1 if targeted else 2):
        fields(concept, ('id','principle','read_order','encoding'))
        name = ident(concept['id'])
        principle = words(concept['principle'])
        structure = (tuple(words(x) for x in array(concept['read_order'], 2)), words(concept['encoding']))
        need(name not in seen and principle not in principles and structure not in structures, 'concepts must differ in ID, structural principle, and read order or encoding')
        seen.add(name)
        principles.add(principle)
        structures.add(structure)
    c = receipt['choice']
    fields(c, ('id','rejected','remove'), ('why',))
    chosen = ident(c['id'])
    need(chosen in seen, 'chosen concept does not exist')
    fields(c['rejected'], sorted(seen - {chosen}))
    for why in c['rejected'].values():
        words(why)
    words(c['remove'])
    if 'why' in c:
        words(c['why'])
    mapped_fields = set()
    for mapping in array(receipt['mappings']):
        fields(mapping, ('field','mark','scale','unit'))
        for value in mapping.values():
            words(value)
        mapped_fields.add(mapping['field'])
    if 'wallboard' in receipt:
        check_wallboard(receipt['wallboard'], seen, chosen, mapped_fields)
    if 'wallboard_coverage' in receipt:
        check_wallboard_coverage(receipt['wallboard_coverage'])
    locale(receipt['locale'])
    viewports = {}
    for vp in array(receipt['viewports']):
        fields(vp, ('id','width','height','device_scale'))
        name = ident(vp['id'])
        need(name not in viewports, 'duplicate viewport')
        wh = vp['width'], vp['height']
        scale = vp['device_scale']
        need(all(type(x) is int and 0 < x <= 100000 for x in wh), 'invalid CSS dimensions')
        need(type(scale) in (float,int) and 0 < scale <= 16, 'invalid device_scale')
        # CSS size × declared scale, round to nearest device pixel (ties up).
        viewports[name] = tuple(int(x * Decimal(str(scale)) + Decimal('.5')) for x in wh)
        need(min(viewports[name]) > 0, 'device dimensions must be positive')

    if wallboard_acceptance:
        need('wallboard_trial' in receipt and 'wallboard_design' in receipt,
             'wall acceptance requires trial and design receipts')
    if 'wallboard_trial' in receipt:
        check_wallboard_trial(receipt['wallboard_trial'], root, seen, chosen, viewports,
                              receipt.get('wallboard_design'), plan_only, wallboard_acceptance)
    if plan_only and not any(k in receipt for k in ('evidence','revision')):
        if 'wallboard_design' in receipt:
            check_wallboard_design(receipt['wallboard_design'], viewports, mapped_fields, {}, True)
        return 'plan valid; screenshots and decisions not verified'
    need('evidence' in receipt and 'revision' in receipt, 'evidence and revision required together (or omit both for --plan-only)')
    evidence = {}
    for item in array(receipt['evidence']):
        fields(item, ('viewport','status'), ('path','sha256','reason'))
        name = ident(item['viewport'])
        need(name in viewports and name not in evidence, 'unknown or duplicate evidence viewport')
        status = item['status']
        need(status in ('captured','not-run','not-verified'), 'invalid evidence status')
        if status == 'captured':
            need('path' in item and 'reason' not in item, 'captured evidence requires path, not reason')
            relative_png(item['path'])
            sha = item.get('sha256')
            need('sha256' not in item or (isinstance(sha, str) and re.fullmatch('[a-f0-9]{64}', sha)), 'invalid SHA-256')
            if not plan_only:
                png(item['path'], root, viewports[name], sha)
        else:
            need('path' not in item and 'sha256' not in item, 'unverified evidence must not attach a PNG/hash claim')
            words(item.get('reason'))
        evidence[name] = status
    need(evidence.keys() == viewports.keys(), 'declare evidence status for every target viewport')
    if 'wallboard_design' in receipt:
        check_wallboard_design(receipt['wallboard_design'], viewports, mapped_fields, evidence, plan_only)
    if wallboard_acceptance:
        need(receipt['wallboard_design'].get('critique', {}).get('status') == 'observed',
             'wall acceptance requires an observed native critique')
        need(all(status == 'captured' for status in evidence.values()),
             'wall acceptance requires captures at all declared viewports')
    rev = receipt['revision']
    if isinstance(rev, dict) and 'stop_reason' in rev:
        fields(rev, ('stop_reason',))
        words(rev['stop_reason'])
    else:
        fields(rev, ('issue','change','recheck'))
        words(rev['issue'])
        words(rev['change'])
        fields(rev['recheck'], ('viewport','status','note'))
        name = ident(rev['recheck']['viewport'])
        status = rev['recheck']['status']
        need(name in evidence, 'unknown recheck viewport')
        words(rev['recheck']['note'])
        need(status in ('observed','not-run','not-verified'), 'invalid recheck status')
        need(status != 'observed' or evidence[name] == 'captured', 'observed recheck requires captured evidence')
        need(not wallboard_acceptance or status == 'observed',
             'wall acceptance requires an observed recheck after revision')
    if plan_only:
        return 'plan valid; screenshots not checked'
    count = sum(s == 'captured' for s in evidence.values())
    return f'{count}/{len(evidence)} screenshot headers checked; visual, mapping and approval claims not verified'


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('receipt', type=Path)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--plan-only', action='store_true')
    mode.add_argument('--wallboard-acceptance', action='store_true')
    p.add_argument('--root', type=Path, help='evidence root (default: receipt directory)')
    args = p.parse_args(argv)
    try:
        root = (args.root or args.receipt.parent).resolve(strict=True)
        need(root.is_dir(), 'evidence root must be a directory')
        print(check(json.loads(args.receipt.read_text(encoding='utf8')), root, args.plan_only, args.wallboard_acceptance))
    except (ValueError, OSError, RuntimeError) as exc:
        print(f'design receipt: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
