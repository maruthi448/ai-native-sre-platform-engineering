"""Day 1: Corrected version of the AI-generated CPU-monitoring exercise."""


def check_cpu(services: list[str], threshold: float) -> list[str]:
    """Return a classification for every service; do not stop at the first."""
    output = []
    for record in services:
        name, raw_cpu = record.split("|")
        cpu = float(raw_cpu.strip().removesuffix("%"))
        status = "HIGH CPU" if cpu > threshold else "NORMAL"
        output.append(f"{name}: {status}")
    return output


if __name__ == "__main__":
    services = [
        "picking-api|87.5%",
        "dispatch-api|65%",
        "packing-api|80%",
        "prepick-api|95.2%",
    ]
    for line in check_cpu(services, 80):
        print(line)
