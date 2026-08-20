import copy,pytest
from windows_service_baseline_auditor.core import InputError,audit_document,format_text
BASE={'records': [{'name': 'name-1', 'running': True, 'expected_running': True, 'start_type': 'automatic'}]}
def clean(): return copy.deepcopy(BASE)
def codes(r): return {x["code"] for x in r["findings"]}
def test_clean_passes(): assert audit_document(clean())["status"]=="pass"
def test_document_shape():
    with pytest.raises(InputError): audit_document([])
def test_records_required():
    with pytest.raises(InputError): audit_document({})
def test_record_shape():
    with pytest.raises(InputError): audit_document({"records":["bad"]})
def test_required_field():
    d=clean(); del d["records"][0]["name"]; assert "missing_required_field" in codes(audit_document(d))
def test_duplicate():
    d=clean(); d["records"].append(copy.deepcopy(d["records"][0])); assert "duplicate_value" in codes(audit_document(d))
def test_policy_violation():
    data=clean(); data["records"][0]["running"]=False; assert audit_document(data)["finding_count"]>=1
def test_text_output():
    d=clean(); del d["records"][0]["name"]; assert "FAIL" in format_text(audit_document(d))
def test_json_contract_count(): assert audit_document(clean())["finding_count"]==0
