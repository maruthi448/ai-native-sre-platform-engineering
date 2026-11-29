"""Reference solutions after Day 1 completion."""


def contains_duplicate_bruteforce(order_ids: list[int]) -> bool:
    for i in range(len(order_ids)):
        for j in range(i + 1, len(order_ids)):
            if order_ids[i] == order_ids[j]:
                return True
    return False


def contains_duplicate_set(order_ids: list[int]) -> bool:
    seen_ids: set[int] = set()
    for order_id in order_ids:
        if order_id in seen_ids:
            return True
        seen_ids.add(order_id)
    return False


if __name__ == "__main__":
    example = [1001, 1002, 1003, 1001]
    print(contains_duplicate_bruteforce(example))
    print(contains_duplicate_set(example))
