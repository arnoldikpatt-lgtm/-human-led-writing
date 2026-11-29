import importlib.util,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/human-led-writing'
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
check=load('check_output',SKILL/'scripts/check_output.py').check
summarize=load('analyze',ROOT/'pilot/analyze.py').summarize
class ReleaseTests(unittest.TestCase):
    def test_metadata(self):
        s=(SKILL/'SKILL.md').read_text();front=s.split('---',2)[1];name=re.search(r'^name: (.+)$',front,re.M).group(1)
        self.assertEqual(name,SKILL.name);self.assertRegex(name,r'^[a-z0-9]+(?:-[a-z0-9]+)*$');self.assertLessEqual(len(name),64);self.assertLessEqual(len(re.search(r'^description: (.+)$',front,re.M).group(1)),1024);self.assertIn('version: "1.0.0"',front);self.assertLess(len(s.splitlines()),500)
    def test_references(self):
        s=(SKILL/'SKILL.md').read_text()
        for ref in re.findall(r'`((?:references|assets|scripts)/[^`]+)`',s):self.assertTrue((SKILL/ref).is_file(),ref)
    def test_cases(self):
        cases=json.loads((ROOT/'evaluation/cases.json').read_text());self.assertGreaterEqual(len(cases),15);self.assertEqual(len({c['id'] for c in cases}),len(cases));self.assertTrue(all(c['input'] and c['expected'] for c in cases))
    def test_word_limit(self):self.assertFalse(check('one two three',max_words=2)['passed'])
    def test_sentence_limit(self):self.assertFalse(check('One. Two. Three.',max_sentences=2)['passed']);self.assertTrue(check('One. Two.',min_sentences=2,max_sentences=2)['passed'])
    def test_literals(self):self.assertFalse(check('keep x',forbidden=['x'],required=['z'])['passed']);self.assertTrue(check('keep 42',required=['42'])['passed'])
    def test_empty(self):self.assertEqual(check('')['sentences_heuristic'],0)
    def test_synthetic_excluded(self):
        r=json.loads((ROOT/'pilot/record-example.jsonl').read_text());self.assertEqual(summarize([r])['eligible'],0);self.assertEqual(summarize([r],True)['paired_unaided_scores']['median_change'],0.5)
    def test_withdrawal(self):
        r={'participant_id':'a','consent':True,'withdrawn':True,'synthetic':False};self.assertEqual(summarize([r])['eligible'],0)
    def test_missing_not_zero(self):
        r={'participant_id':'a','consent':True,'withdrawn':False,'synthetic':False};s=summarize([r]);self.assertEqual(s['paired_unaided_scores']['missing'],1);self.assertIsNone(s['paired_unaided_scores']['median_change']);self.assertEqual(s['completion']['answered'],0)
    def test_duplicate_id(self):
        r={'participant_id':'a','consent':True,'withdrawn':False,'synthetic':False};self.assertRaises(ValueError,summarize,[r,r])
    def test_invalid_rating(self):
        r={'participant_id':'a','consent':True,'withdrawn':False,'synthetic':False,'feedback_usefulness':8};self.assertRaises(ValueError,summarize,[r])
