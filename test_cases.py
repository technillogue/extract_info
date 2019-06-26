import pdb
from typing import Dict, List
import pytest
import extract_info
# test accuracy

CASES: List[Dict[str, List[str]]] = [
    {'line':
     ['1/11/19 -- 8 - 9 am -- Riley Quinn -- 555-010-0007 -- ViralGains 10 Psot Office Square Reese. -- cr card charged 1/9/19'],
     'emails': [],
     'phones': ['5550100007'],
     'names': ['Riley Quinn']},
    {'line': ['8/2/18, rain date 8/9/18 -- done by 4 pm -- Frankie -- 555-010-0003 -- redacted3@example.com -- 85 Northern Ave. it’s located right next to district 12.'],
     'emails': ['redacted3@example.com'],
     'phones': ['5550100003'],
     'names': ['Frankie']}
]


@pytest.fixture(params=CASES)
def case(request) -> Dict[str, List[str]]:
    return request.param


def test_cases(case):
    line = case["line"][0]
    actual = extract_info.extract_info(line)
    if actual != case:
        pdb.set_trace()
        actual = extract_info.extract_info(line)
    assert actual == case
