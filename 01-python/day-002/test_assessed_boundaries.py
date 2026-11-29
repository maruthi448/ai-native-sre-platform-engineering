"""Executable regression tests for the *already assessed* Day 2 boundary exercises.

All data and thresholds are synthetic. Python 3.10+; no third-party packages.
This file intentionally does not reveal answers to the pending functions assessment.
Run: python -m unittest discover -s 01-python/day-002 -p 'test_*.py' -v
"""
import contextlib
import io
import unittest


def student_memory_condition(memory, threshold):
    """Faithful logic from Q1, output captured for testing."""
    if memory >= threshold:
        print(f"Alert: HIGH MEMORY")


def student_latency_condition(latency, threshold):
    """Faithful logic from Q2."""
    if latency > threshold:
        print("HIGH LATENCY")
    else:
        print("NORMAL")


def student_kafka_condition(consumer_lag):
    """Faithful branch ordering and predicates from Q3."""
    if consumer_lag < 5000:
        print("NORMAL")
    elif consumer_lag >= 5000 and consumer_lag <= 10000:
        print("WARNING")
    elif consumer_lag > 10000:
        print("CRITICAL")
    else:
        print("")


def student_certificate_condition(remaining_days):
    """Faithful conditional logic from Q4."""
    if remaining_days < 0:
        status = "EXPIRED"
    elif remaining_days <= 60:
        status = "RENEWAL REQUIRED"
    else:
        status = "VALID"
    print(status)


def printed(function, *args):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        function(*args)
    return buffer.getvalue().strip()


class Day2BoundaryTests(unittest.TestCase):
    def test_kubernetes_memory(self):
        for memory, expected in [(89, ""), (90, "Alert: HIGH MEMORY"), (91, "Alert: HIGH MEMORY")]:
            with self.subTest(memory=memory):
                self.assertEqual(printed(student_memory_condition, memory, 90), expected)

    def test_api_latency(self):
        for latency, expected in [(999, "NORMAL"), (1000, "NORMAL"), (1001, "HIGH LATENCY")]:
            with self.subTest(latency=latency):
                self.assertEqual(printed(student_latency_condition, latency, 1000), expected)

    def test_kafka_lag(self):
        for lag, expected in [
            (4999, "NORMAL"),
            (5000, "WARNING"),
            (5001, "WARNING"),
            (9999, "WARNING"),
            (10000, "WARNING"),
            (10001, "CRITICAL"),
        ]:
            with self.subTest(lag=lag):
                self.assertEqual(printed(student_kafka_condition, lag), expected)

    def test_certificate_renewal(self):
        for days, expected in [
            (-1, "EXPIRED"),
            (0, "RENEWAL REQUIRED"),
            (60, "RENEWAL REQUIRED"),
            (61, "VALID"),
        ]:
            with self.subTest(days=days):
                self.assertEqual(printed(student_certificate_condition, days), expected)


if __name__ == "__main__":
    unittest.main()
