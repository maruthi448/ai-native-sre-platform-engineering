"""Day 1: Parse a pipe-delimited synthetic Kubernetes application log."""


def classify_log(log_entry: str, latency_threshold: float = 1000) -> dict:
    level, service, code, latency = log_entry.split("|")
    status_code = int(code)
    latency_ms = float(latency)
    critical = status_code >= 500 or latency_ms > latency_threshold
    return {
        "level": level,
        "service": service,
        "status_code": status_code,
        "latency_ms": latency_ms,
        "classification": "CRITICAL" if critical else "NORMAL",
    }


if __name__ == "__main__":
    print(classify_log("ERROR|checkout-api|503|1250.5"))
