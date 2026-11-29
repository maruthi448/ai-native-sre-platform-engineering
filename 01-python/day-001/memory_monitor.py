"""Day 1: Node memory-utilization exercise."""


def check_memory(total_memory: str, used_memory: str, threshold: float) -> tuple[float, float, str]:
    total = float(total_memory)
    used = float(used_memory)
    if total <= 0 or used < 0 or used > total:
        raise ValueError("Memory quantities must satisfy 0 <= used <= total and total > 0")
    available = total - used
    utilization = used / total * 100
    status = "HIGH MEMORY" if utilization > threshold else "NORMAL"
    return available, utilization, status


if __name__ == "__main__":
    available, utilization, status = check_memory("16", "12", 70)
    print(f"Available Memory: {available:g}")
    print(f"Memory Utilization: {utilization:.1f}%")
    print(f"Status: {status}")
