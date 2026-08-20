from __future__ import annotations
from typing import Any
PROFILE={
    "allowed": {
        "start_type": [
            "automatic",
            "manual",
            "disabled"
        ]
    },
    "false": [],
    "match": {
        "running": "expected_running"
    },
    "max": {},
    "min": {},
    "nonempty": [
        "name"
    ],
    "required": [
        "name",
        "running",
        "expected_running",
        "start_type"
    ],
    "true": [],
    "unique": [
        "name"
    ]
}
class InputError(ValueError): pass
def finding(code,msg,index=None): return {"code":code,"message":msg,"record_index":index}
def audit_document(document):
    if not isinstance(document,dict): raise InputError("document must be an object")
    records=document.get("records")
    if not isinstance(records,list): raise InputError("'records' must be a list")
    findings=[]; seen={f:{} for f in PROFILE["unique"]}
    for i,r in enumerate(records):
        if not isinstance(r,dict): raise InputError(f"records[{i}] must be an object")
        for f in PROFILE["required"]:
            if f not in r: findings.append(finding("missing_required_field",f"missing required field: {f}",i))
        for f in PROFILE["nonempty"]:
            if f in r and (not isinstance(r[f],str) or not r[f].strip()): findings.append(finding("empty_value",f"{f} must be non-empty",i))
        for f in PROFILE["unique"]:
            if f in r:
                v=r[f]
                if v in seen[f]: findings.append(finding("duplicate_value",f"duplicate {f}: {v}",i))
                else: seen[f][v]=i
        for f in PROFILE["true"]:
            if f in r and r[f] is not True: findings.append(finding("expected_true",f"{f} is not true",i))
        for f in PROFILE["false"]:
            if f in r and r[f] is not False: findings.append(finding("expected_false",f"{f} is not false",i))
        for f,m in PROFILE["min"].items():
            if f in r:
                v=r[f]
                if not isinstance(v,(int,float)): findings.append(finding("invalid_number",f"{f} must be numeric",i))
                elif v<m: findings.append(finding("below_minimum",f"{f}={v} below {m}",i))
        for f,m in PROFILE["max"].items():
            if f in r:
                v=r[f]
                if not isinstance(v,(int,float)): findings.append(finding("invalid_number",f"{f} must be numeric",i))
                elif v>m: findings.append(finding("above_maximum",f"{f}={v} above {m}",i))
        for f,allowed in PROFILE["allowed"].items():
            if f in r and r[f] not in allowed: findings.append(finding("value_not_allowed",f"{f} has unsupported value",i))
        for left,right in PROFILE["match"].items():
            if left in r and right in r and r[left]!=r[right]: findings.append(finding("baseline_mismatch",f"{left} does not match {right}",i))
    return {"status":"pass" if not findings else "fail","record_count":len(records),"finding_count":len(findings),"findings":findings}
def format_text(report):
    if not report["findings"]: return f"PASS records={report['record_count']} findings=0"
    return "\n".join([f"FAIL records={report['record_count']} findings={report['finding_count']}"]+[f"{x['code']}: {x['message']}" for x in report["findings"]])
