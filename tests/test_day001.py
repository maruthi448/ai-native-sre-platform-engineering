import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(rel):
    spec = importlib.util.spec_from_file_location("learning_" + Path(rel).stem, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_cpu_boundary():
    f = load("01-python/day-001/cpu_monitor.py").check_cpu
    assert f("api", "79.99%", 80) == "NORMAL"
    assert f("api", "80%", 80) == "NORMAL"
    assert f("api", "80.01%", 80) == "HIGH CPU"
    assert f("api", "85%", 90) == "NORMAL"


def test_memory_boundary():
    f = load("01-python/day-001/memory_monitor.py").check_memory
    assert f("16", "12", 70) == (4.0, 75.0, "HIGH MEMORY")
    assert f("10", "7", 70)[2] == "NORMAL"


def test_log_analyzer():
    f = load("01-python/day-001/log_analyzer.py").classify_log
    assert f("ERROR|checkout-api|503|1250.5")["classification"] == "CRITICAL"
    assert f("INFO|checkout-api|200|1000.0")["classification"] == "NORMAL"
    assert f("WARN|checkout-api|499|1000.1")["classification"] == "CRITICAL"
    assert f("WARN|checkout-api|502|200.0")["classification"] == "CRITICAL"


def test_review_batch_and_parameter():
    f = load("01-python/day-001/code_review.py").check_cpu
    records = ["picking-api|87.5%", "dispatch-api|65%", "packing-api|80%", "prepick-api|95.2%"]
    assert f(records, 80) == [
        "picking-api: HIGH CPU", "dispatch-api: NORMAL",
        "packing-api: NORMAL", "prepick-api: HIGH CPU",
    ]
    assert f(["api|85%"], 90) == ["api: NORMAL"]
    assert f([], 80) == []
