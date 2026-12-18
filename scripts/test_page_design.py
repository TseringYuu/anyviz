import copy
import hashlib
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import zlib

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO_ROOT / 'skills' / 'anyviz'
sys.path.insert(0, str(SKILL_ROOT / 'scripts'))

from check_page_design import check

SAMPLE = SKILL_ROOT / 'templates/page-design-receipt.json'


def image(w,h,pixel=0):
    def chunk(kind,data):
        return struct.pack('!I',len(data))+kind+data+struct.pack('!I',zlib.crc32(kind+data))
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR', struct.pack('!IIBBBBB',w,h,8,0,0,0,0))+chunk(b'IDAT',zlib.compress((b'\0'+bytes([pixel])*w)*h))+chunk(b'IEND',b'')


class DesignTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name).resolve()
        self.r = json.loads(SAMPLE.read_text())

    def valid(self, plan=False):
        return check(self.r, self.root, plan)

    def invalid(self, message):
        with self.assertRaisesRegex((ValueError,OSError), message):
            self.valid()

    def capture(self):
        self.r['viewports'][0].update(width=20,height=10,device_scale=1.25)
        data = image(25,13)
        (self.root/'screen.png').write_bytes(data)
        self.r['evidence'][0] = dict(viewport='desktop',status='captured',path='screen.png',sha256=hashlib.sha256(data).hexdigest())

    def test_plan_only(self):
        del self.r['evidence'],self.r['revision']
        self.assertIn('plan valid',self.valid(True))
        self.invalid('required together')

    def test_missing_concepts(self):
        self.r['concepts'].pop()
        self.invalid('at least 2')

    def test_duplicate_concepts(self):
        self.r['concepts'][1] = copy.deepcopy(self.r['concepts'][0])
        self.r['concepts'][1].update(id='directory',principle='Reworded')
        self.invalid('concepts must differ')

    def test_unrendered(self):
        self.assertIn('0/1 screenshot',self.valid())
        self.r['evidence'][0]['status'] = 'approved'
        self.invalid('invalid evidence status')

    def test_no_unseen_recheck(self):
        self.r['revision'] = dict(issue='Clipped title',change='Try one shorter headline',recheck=dict(viewport='desktop',status='observed',note='Clipping gone'))
        self.invalid('requires captured evidence')

    def test_locale(self):
        self.r['locale'] = 'xx-ZZ'
        self.invalid('unsupported locale')

    def test_hash_and_dimension(self):
        self.capture()
        self.assertIn('1/1 screenshot',self.valid())
        del self.r['evidence'][0]['sha256']
        self.assertIn('1/1 screenshot',self.valid())
        self.r['evidence'][0]['sha256']='0'*64
        self.invalid('SHA-256 mismatch')
        (self.root/'screen.png').write_bytes(image(25,12))
        self.invalid('dimensions do not match')

    def test_missing_png_or_path(self):
        self.capture()
        (self.root/'screen.png').unlink()
        self.invalid('No such file')
        del self.r['evidence'][0]['path']
        self.invalid('requires path')

    def test_corrupt_header(self):
        self.capture()
        (self.root/'screen.png').write_bytes(b'not an image')
        self.invalid('invalid PNG')

    def test_traversal(self):
        self.capture()
        self.r['evidence'][0]['path']='a/../../screen.png'
        self.invalid('under evidence root')
        self.r['evidence'][0]['path']='C:\\screen.png'
        self.invalid('safe relative')

    def test_symlink_escape(self):
        self.capture()
        target = self.root/'screen.png'
        directory = self.root/'sub'
        directory.mkdir()
        (directory/'screen.png').symlink_to(target)
        with self.assertRaisesRegex(ValueError,'within evidence root'):
            check(self.r,directory)

    def test_unverifiable_chart_claim(self):
        self.capture()
        self.r['mappings'][0]['scale']='Claims a logarithmic scale from zero (physically impossible)'
        self.assertIn('mapping and approval claims not verified',self.valid())
        self.r['mappings'][0]['mark']='  '
        self.invalid('nonempty')

    def test_unchanged_paper_not_in_scope(self):
        pdf = self.root/'unchanged-paper.pdf'
        pdf.write_bytes(b'%PDF-1.4\nExisting paper figure')
        result = self.valid()
        self.assertIn('0/1 screenshot',result)
        self.assertEqual(pdf.read_bytes(),b'%PDF-1.4\nExisting paper figure')

    def wallboard(self):
        plan = {
            'reference_concept': 'directory',
            'subject_concept': 'ranked',
            'source_relation': 'Only eligible shipments enter the same weekly comparison.',
            'lead_mapping': self.r['mappings'][0]['field'],
            'counterfactual': {
                'input_change': 'Move one eligible shipment into the late group.',
                'expected_change': 'The selected region has a larger late rate and longer bar.',
                'expected_invariant': 'The weekly comparison period and scale are unchanged.',
            },
            'resting_readout': 'Static order and direct labels give region, rate, and source week.',
        }
        self.r['wallboard'] = plan
        return plan

    def test_wallboard_plan_and_old_receipt(self):
        old = self.valid()
        self.wallboard()
        self.assertEqual(self.valid(), old)

    def test_wallboard_rejects_cosmetic_rewordings_instead_of_pair(self):
        plan = self.wallboard()
        plan['subject_concept'] = plan['reference_concept']
        self.invalid('two distinct plan concepts')
        plan['subject_concept'] = 'not-in-plan'
        self.invalid('two distinct plan concepts')

    def test_wallboard_chosen_concept_in_pair(self):
        self.wallboard()
        self.r['concepts'].append(dict(id='third', principle='Some other structure',
            read_order=['Time range', 'Region'], encoding='Text'))
        self.r['choice'].update(id='third', rejected={'ranked':'First reason','directory':'Second reason'})
        self.invalid('one of the compared concepts')

    def test_wallboard_source_mapping_cannot_drift(self):
        plan = self.wallboard()
        plan['lead_mapping'] = 'same sounding metric'
        self.invalid('exactly name a mapping field')

    def test_wallboard_counterfactual_needs_a_distinct_invariant(self):
        plan = self.wallboard()
        example = plan['counterfactual']
        example['expected_invariant'] = example['expected_change'].lower() + '!'
        self.invalid('must not repeat')

    def test_wallboard_needs_readable_resting_frame(self):
        plan = self.wallboard()
        plan['resting_readout'] = '  '
        self.invalid('nonempty')

    def coverage(self):
        self.wallboard()
        source = dict(id='deliveries', provenance='Synthetic shipping ledger',
                      grain='One shipment', window='Last complete week', limits='No subcontractor data')
        fields = [dict(id=key, source='deliveries', role=role, definition=definition)
                  for key, role, definition in (
                      ('region', 'dimension', 'Destination region'),
                      ('late', 'measure', 'One if received after the original promise'),
                      ('service', 'dimension', 'Service band'),
                      ('memo', 'metadata', 'Internal note not needed for this question'))]
        outcome = dict(id='rate', question='Which region has the highest late share?',
                       fields=['region', 'late'], scope='All regions in the last complete week',
                       basis='Late shipment count divided by eligible shipment count',
                       limit='Small groups are volatile', disposition='lead',
                       reason='Identifies the region for follow-up')
        subgroup = dict(outcome, id='service_mix', question='Does the difference survive within service bands?',
                        fields=['region', 'late', 'service'], disposition='support')
        deferred = dict(outcome, id='memo_audit', question='Which entries contain an exception memo?',
                        fields=['memo'], disposition='deferred', reason='For near-screen investigation only')
        unsupported = dict(outcome, id='carrier', question='Which subcontractor caused delays?',
                           fields=['late'], disposition='unsupported', missing='Subcontractor attribution')
        redundant = dict(outcome, id='rate_repeat', question='Which region would top a second plot of the rates?',
                         disposition='redundant', covered_by='rate', reason='Same rates as the lead')
        link = {'from': 'rate', 'to': 'service_mix', 'keys': ['region'],
                'effect': 'The same region is split into service bands',
                'invariant': 'The observation window stays the last complete week'}
        coverage = dict(sources=[source], inventory=fields,
                        judgments=[outcome, subgroup, deferred, unsupported, redundant], links=[link],
                        field_omissions=[dict(field='memo', reason='Outside the shared viewing task')])
        self.r['wallboard_coverage'] = coverage
        return coverage

    def test_coverage_distinguishes_retained_and_omitted(self):
        self.coverage()
        self.assertIn('plan valid', self.valid(True))
        self.assertIn('0/1 screenshot', self.valid())

    def test_coverage_does_not_enforce_number_of_judgments_or_links(self):
        plan = self.coverage()
        plan['judgments'] = plan['judgments'][:1]
        plan['field_omissions'].append(dict(field='service', reason='Sparse observations by service'))
        plan['links'] = []
        self.assertIn('plan valid', self.valid(True))

    def test_coverage_demands_omission_review_for_deferred_fields_too(self):
        plan = self.coverage()
        plan['field_omissions'] = []
        self.invalid('review every inventoried field')

    def test_coverage_rejects_imaginary_input_or_source(self):
        plan = self.coverage()
        plan['judgments'][0]['fields'].append('imaginary')
        self.invalid('unknown or duplicated coverage fields')
        plan['judgments'][0]['fields'].pop()
        plan['inventory'][0]['source'] = 'imaginary'
        self.invalid('unknown source')

    def test_coverage_does_not_link_a_dimension_missing_on_one_side(self):
        plan = self.coverage()
        plan['links'][0]['keys'] = ['service']
        self.invalid('keys must be shared')
        plan['links'][0]['keys'] = ['region']
        plan['links'][0]['to'] = 'carrier'
        self.invalid('connect distinct retained judgments')

    def test_coverage_allows_parallel_evidence_if_distinct_scope_is_explained(self):
        plan = self.coverage()
        plan['links'] = []
        self.invalid('nonempty text')
        plan['no_links_reason'] = 'The views use separate windows and cannot share filters.'
        self.assertIn('plan valid', self.valid(True))

    def test_coverage_identifies_duplicate_or_unsubstantiated_judgments(self):
        plan = self.coverage()
        copy_judgment = dict(plan['judgments'][0], id='duplicate')
        plan['judgments'].append(copy_judgment)
        self.invalid('duplicate coverage judgment')
        plan['judgments'].pop()
        del plan['judgments'][3]['missing']
        self.invalid('must state what evidence is missing')

    def test_coverage_equivalence_requires_a_retained_target(self):
        plan = self.coverage()
        plan['judgments'][-1]['covered_by'] = 'memo_audit'
        self.invalid('covered_by must name a retained judgment')

    def wall_design(self):
        plan = {
            'native_viewport': 'desktop',
            'reading_conditions': 'Notice the lead across the room; read exact counts nearby.',
            'direction': 'Let the alignment of departure and arrival set the reading rhythm.',
            'focal_zone': 'relationship',
            'system': {
                'rhythm': 'Lead spans the subject axis; labels are separated by a quiet gutter.',
                'typography': 'Align the large counts and keep the labels at one scale.',
                'materials': 'Thin boundaries distinguish context from the observation.',
                'color_roles': 'Keep the one alert distinct from entity identifiers.',
            },
            'zones': [{
                'id': 'relationship', 'job': 'See the important comparison first.',
                'space': 'Allocate the width needed for the largest observed set.',
                'encoding': 'Shared ordering and direct labels.',
                'reason': 'Aligned comparisons should stay aligned.',
            }],
            'treatments': [],
            'critique': {'status': 'not-run', 'reason': 'This is a structural fixture, not a rendered wall.'},
        }
        self.r['wallboard_design'] = plan
        return plan

    def test_wall_design_does_not_require_more_charts_or_motion(self):
        old = self.valid()
        self.wall_design()
        self.assertEqual(self.valid(), old)

    def test_wall_design_plan_only_can_omit_review(self):
        plan = self.wall_design()
        del self.r['evidence'], self.r['revision'], plan['critique']
        self.assertIn('plan valid', self.valid(True))

    def test_wall_design_checked_run_requires_review_or_explicit_caveat(self):
        plan = self.wall_design()
        del plan['critique']
        self.invalid('record a wall critique')
        plan['critique'] = {'status': 'not-verified', 'reason': 'No rendering available here.'}
        self.assertIn('0/1 screenshot', self.valid())

    def test_wall_design_validates_real_focal_zone_and_native_dimensions(self):
        plan = self.wall_design()
        plan['native_viewport'] = 'imaginary'
        self.invalid('declared native viewport')
        plan['native_viewport'] = 'desktop'
        plan['focal_zone'] = 'imaginary'
        self.invalid('focal zone must name')

    def test_wall_design_separates_data_treatments_from_atmosphere(self):
        plan = self.wall_design()
        item = dict(purpose='atmosphere', design='Subtle separation from the surrounding bezel.',
                    at_rest='The evidence remains in the same foreground.',
                    reduced_motion='The background stays quiet.')
        plan['treatments'] = [item]
        self.assertIn('0/1 screenshot', self.valid())
        item['mapping'] = self.r['mappings'][0]['field']
        self.invalid('only data treatments')
        item['purpose'] = 'data'
        self.assertIn('0/1 screenshot', self.valid())
        item['mapping'] = 'unregistered'
        self.invalid('exact mapping field')

    def test_wall_design_treatment_must_have_reduced_motion_plan(self):
        plan = self.wall_design()
        plan['treatments'] = [dict(purpose='transition', design='Maintain selection continuity.',
                                   at_rest='The selected item is labeled.')]
        self.invalid('missing reduced_motion')

    def test_wall_design_only_claims_observation_with_native_capture_and_notes(self):
        plan = self.wall_design()
        plan['critique'] = {
            'status': 'observed', 'silhouette': 'Visual focus is distinct.',
            'native_read': 'No important letters at the panel break.',
            'coherence': 'The context uses a quieter material.',
            'resting': 'The two states retain the same key label.',
            'decision': 'Fixtures only; these are not real inspection observations.',
        }
        self.invalid('requires native viewport capture')
        self.capture()
        self.assertIn('1/1 screenshot', self.valid())
        del plan['critique']['resting']
        self.invalid('missing resting')


    def trial(self, mode='composition', captured=True):
        design = self.wall_design()
        if captured:
            self.capture()
            design['critique'] = dict(status='observed',
                silhouette='The ranked field remains dominant without headings.',
                native_read='The source window and last complete row fit.',
                coherence='The supporting lookup is quieter than the comparison.',
                resting='The specific region and threshold remain visible on the still.',
                decision='No scene changes for this structural fixture.')
        plan = dict(mode=mode,
            thesis=dict(task='Locate the late region for follow-up.',
                relation='Compare late shares on the same scope and scale.',
                first_view='The longest late-share mark indicates the priority.',
                proof='Read the matching eligible-shipment denominator.'),
            checks=dict(
                silhouette=dict(status='pass', observed='The comparison reads ahead of the detail.'),
                evidence_path=dict(status='pass', mode='static',
                    step='Find the strongest mark and confirm its exact eligible count.',
                    observed='The selected data fixture keeps the count beside the mark.',
                    invariant='The eligible-shipment definition and week hold.')))
        if mode == 'composition':
            protos = [
                dict(concept='directory', mechanism='Locate an entity by known name first.',
                    observed='Clear lookup, weak broad comparison.'),
                dict(concept='ranked', mechanism='Compare aligned marks before exact lookup.',
                    observed='The outlying region has a visible position and measure.'),
            ]
            if captured:
                for index, proto in enumerate(protos):
                    name = f'prototype-{index}.png'
                    data = image(25,13,pixel=1+index)
                    (self.root/name).write_bytes(data)
                    proto.update(path=name,sha256=hashlib.sha256(data).hexdigest())
            plan['comparison'] = dict(viewport='desktop',
                                      snapshot='Same synthetic eligible-shipment snapshot.',
                                      prototypes=protos)
            craft = dict(crop_size=[25,13], status='pass' if captured else 'unverified',
                titles=[dict(zone=design['focal_zone'],silhouette='Lead count anchors the comparison axis.',
                             glyphs='Wide numeric figure; fallback retains equal advance.')],
                solo_reason='One meaningful zone exists in this structural fixture.',
                material='An inset surface distinguishes the measurable field.',
                insets='Lowest marks preserve the design target under fallback and focus.',
                copy='Keep units; move redundant exact mentions into lookup.')
            if captured:
                craft['captures'] = {}
                for index, label in enumerate(('intended','stripped')):
                    name = f'craft-{label}.png'
                    data = image(25,13,pixel=3+index)
                    (self.root/name).write_bytes(data)
                    craft['captures'][label] = dict(path=name,sha256=hashlib.sha256(data).hexdigest())
            plan['craft'] = craft
        else:
            plan['unchanged'] = 'Corrected size of one field without changing reading order.'
        self.r['wallboard_trial'] = plan
        return plan

    def accept(self):
        return check(self.r, self.root, wallboard_acceptance=True)

    def test_wall_trial_success_requires_final_and_prototype_evidence(self):
        self.trial()
        self.assertIn('1/1 screenshot', self.accept())
        (self.root/'prototype-1.png').unlink()
        with self.assertRaises(OSError):
            self.accept()

    def test_wall_trial_draft_is_allowed_but_not_acceptance(self):
        plan = self.trial(captured=False)
        for proto in plan['comparison']['prototypes']:
            proto['observed'] = 'No render available yet.'
        plan['checks']['silhouette'].update(status='unverified',observed='No rendered pixels.')
        self.assertIn('0/1 screenshot', self.valid())
        with self.assertRaisesRegex(ValueError,'requires a rendered capture'):
            self.accept()

    def test_wall_trial_does_not_approve_a_failed_observation_or_recheck(self):
        plan = self.trial()
        plan['checks']['silhouette'].update(status='fail',observed='The boxes still look interchangeable.')
        with self.assertRaisesRegex(ValueError,'passing observed silhouette'):
            self.accept()
        plan['checks']['silhouette']['status'] = 'pass'
        self.r['revision'] = dict(issue='Hierarchy was lost',change='Shifted the support out of the lead',
            recheck=dict(viewport='desktop',status='not-verified',note='Need to repeat the observation'))
        with self.assertRaisesRegex(ValueError,'observed recheck'):
            self.accept()

    def test_wall_trial_disallows_reuse_of_a_single_capture_or_mechanism(self):
        plan = self.trial()
        p,q = plan['comparison']['prototypes']
        q['mechanism'] = p['mechanism']
        with self.assertRaisesRegex(ValueError,'mechanisms must differ'):
            self.accept()
        q['mechanism'] = 'Different reading operation.'
        q['sha256'] = p['sha256']
        with self.assertRaisesRegex(ValueError,'captures must be distinct'):
            self.accept()

    def test_wall_trial_rejects_mismatched_prototype_geometry(self):
        plan = self.trial()
        data = image(24,13)
        item = plan['comparison']['prototypes'][0]
        (self.root/item['path']).write_bytes(data)
        item['sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaisesRegex(ValueError,'dimensions do not match'):
            self.accept()

    def test_targeted_wall_fix_need_not_make_an_alternate(self):
        self.trial(mode='targeted')
        self.r['concepts'] = self.r['concepts'][:1]
        self.r['choice']['rejected'] = {}
        self.assertIn('1/1 screenshot', self.accept())

    def test_legacy_receipts_are_not_implicitly_accepted_as_wallboards(self):
        self.assertIn('0/1 screenshot', self.valid())
        with self.assertRaisesRegex(ValueError,'trial and design receipts'):
            self.accept()


    def test_new_wall_acceptance_needs_module_study_but_legacy_receipt_still_loads(self):
        plan = self.trial()
        del plan['craft']
        self.assertIn('1/1 screenshot', self.valid())
        with self.assertRaisesRegex(ValueError,'requires a craft study'):
            self.accept()

    def test_wall_craft_needs_observed_distinct_same_size_crops(self):
        craft = self.trial()['craft']
        craft['status'] = 'unverified'
        with self.assertRaisesRegex(ValueError,'requires observed craft'):
            self.accept()
        craft['status'] = 'pass'
        craft['crop_size'][1] = 14
        with self.assertRaisesRegex(ValueError,'dimensions do not match'):
            self.accept()
        craft['crop_size'][1] = 13
        craft['captures']['stripped']['sha256'] = craft['captures']['intended']['sha256']
        with self.assertRaisesRegex(ValueError,'captures must be distinct'):
            self.accept()

    def test_wall_craft_references_focal_and_unequal_title_roles(self):
        craft = self.trial()['craft']
        del craft['solo_reason']
        with self.assertRaisesRegex(ValueError,'requires a reason'):
            self.accept()
        self.r['wallboard_design']['zones'].append(dict(id='lookup',job='Exact value detail',
            space='Quiet side zone',encoding='Order labels; read numbers',reason='Supports the lead'))
        craft['titles'].append(dict(craft['titles'][0],zone='lookup'))
        with self.assertRaisesRegex(ValueError,'silhouettes must distinguish'):
            self.accept()
        craft['titles'][1]['silhouette'] = 'Small scope label shares the row header.'
        self.assertIn('1/1 screenshot', self.accept())

    def test_wall_edge_cases_rejects_unverified_or_failed_acceptance(self):
        plan = self.trial()
        plan['checks']['edge_cases'] = dict(
            status='fail',
            cases=['coincident', 'tight_bottom_inset'],
            observed='Coincident mark hid the second entity.',
        )
        with self.assertRaisesRegex(ValueError, 'edge case checks'):
            self.accept()
        plan['checks']['edge_cases']['status'] = 'pass'
        self.assertIn('1/1 screenshot', self.accept())


if __name__ == '__main__':
    unittest.main()
