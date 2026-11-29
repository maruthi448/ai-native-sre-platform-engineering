import importlib.util
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "02-dsa/001-contains-duplicate/reference_solution.py"
s = importlib.util.spec_from_file_location("dsa001", p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)


def test_both_solutions_boolean_and_boundaries():
    cases = [
        ([1001, 1002, 1003, 1001], True),
        ([1001, 1002, 1003, 1004], False),
        ([1001, 1001], True),
        ([1001], False),
        ([], False),
        ([-1, 0, -1], True),
        ([1001, 1002, 1003, 1004, 1004], True),
        ([0, 0], True),
    ]
    for fn in (m.contains_duplicate_bruteforce, m.contains_duplicate_set):
        for ids, expected in cases:
            assert fn(ids) is expected
