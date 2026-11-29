"""Day 1: CPU threshold exercise, using synthetic input only."""


def check_cpu(service_name: str, cpu_usage: str, threshold: float) -> str:
    """Classify CPU strictly above threshold as HIGH CPU."""
    cpu = float(cpu_usage.strip().removesuffix("%"))
    return "HIGH CPU" if cpu > threshold else "NORMAL"


if __name__ == "__main__":
    name, usage, limit = "checkout-service", "87.5%", 80
    print(f"Service: {name}")
    print(f"CPU Usage: {usage}")
    print(f"Status: {check_cpu(name, usage, limit)}")
