import json
import unittest
from pathlib import Path
from research import review
class ResearchTests(unittest.TestCase):
    def setUp(self): self.p=json.loads((Path(__file__).resolve().parents[1]/"fixtures/research-proposal.json").read_text())
    def denied(self,**changes):
        with self.assertRaises(ValueError): review(dict(self.p,**changes))
    def test_shape(self): self.assertTrue(review(self.p)["format_valid"])
    def test_no_approval(self): self.assertFalse(review(self.p)["clinical_or_ethics_approval"])
    def test_patient_data(self): self.denied(data_source="patient")
    def test_human(self): self.denied(human_participants=True)
    def test_clinical(self): self.denied(clinical_use=True)
    def test_approval_claim(self): self.denied(ethics_review="approved")
    def test_rights_claim(self): self.denied(rights_review="approved")
    def test_extra(self): self.denied(patient_record="x")
    def test_id(self): self.denied(project_id="person")
    def test_false_integer(self): self.denied(clinical_use=0)
