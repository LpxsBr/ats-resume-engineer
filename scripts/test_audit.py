import unittest
from audit_resume import audit

class AuditTests(unittest.TestCase):
    def test_sections_english(self):
        self.assertTrue(all(audit('Professional Experience\nTechnical Skills\nEducation')['sections'].values()))
    def test_sections_portuguese(self):
        self.assertTrue(all(audit('Experiência Profissional\nCompetências Técnicas\nFormação Acadêmica')['sections'].values()))
    def test_exact_terms(self):
        r=audit('AngularJS, C++, Node.js',['Angular','C++','Node.js'])
        self.assertEqual(r['matched_count'],2)
    def test_case_deduplication(self):
        self.assertEqual(audit('SQL',['SQL','sql'])['requirement_count'],1)
    def test_empty_requirements(self):
        self.assertIsNone(audit('',[])['literal_coverage_percent'])
    def test_no_requirements(self):
        self.assertNotIn('literal_coverage_percent',audit(''))
    def test_invalid_requirements(self):
        with self.assertRaises(ValueError): audit('',[123])
    def test_placeholders(self):
        self.assertEqual(audit('[Name] TODO')['possible_placeholders'],['[Name]','TODO'])
    def test_email(self):
        self.assertTrue(audit('dev@example.com')['email_present'])
    def test_corruption(self):
        self.assertEqual(audit('bad\ufffd')['replacement_characters'],1)

if __name__=='__main__': unittest.main(verbosity=2)
