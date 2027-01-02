"""Strict fictional research planning metadata, not clinical or ethics approval."""
import json
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FIELDS={"mode","project_id","topic","data_source","human_participants","clinical_use","ethics_review","rights_review"}
def review(proposal):
    if type(proposal) is not dict or set(proposal)!=FIELDS:
        raise ValueError("Unexpected or missing fields")
    if (proposal["mode"]!="fictional-methodology" or type(proposal["project_id"]) is not str
        or not re.fullmatch(r"demo-[a-z0-9-]{1,40}",proposal["project_id"])
        or proposal["topic"] not in ("simulation-accessibility","synthetic-interface-study")
        or proposal["data_source"]!="synthetic-only" or proposal["human_participants"] is not False
        or proposal["clinical_use"] is not False or proposal["ethics_review"]!="not-assessed"
        or proposal["rights_review"]!="pending"):
        raise ValueError("Only fictional, nonclinical planning metadata supported")
    return {"mode":"fictional-methodology","format_valid":True,"clinical_or_ethics_approval":False,"rights_review":"pending"}
if __name__=="__main__":
    print(json.dumps(review(json.loads((ROOT/"fixtures/research-proposal.json").read_text())),indent=2))
