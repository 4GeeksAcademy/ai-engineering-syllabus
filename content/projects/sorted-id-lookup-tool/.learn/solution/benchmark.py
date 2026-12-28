from time import perf_counter

from make_ids import make_ids
from search import binary_search, build_index, dict_search, linear_search

SIZES = [1_000, 100_000]
MISSING_IDS = [f"NXV-{number}" for number in range(900_000, 900_050)]


def to_milliseconds(start):
    return (perf_counter() - start) * 1000


def time_searches(search, data, targets):
    found = 0
    start = perf_counter()
    for target in targets:
        if search(data, target) != -1:
            found += 1
    return to_milliseconds(start), found


def measure(amount):
    ids = make_ids(amount)
    targets = ids[:50] + MISSING_IDS

    start = perf_counter()
    sorted_ids = sorted(ids)
    sort_time = to_milliseconds(start)

    start = perf_counter()
    index = build_index(ids)
    index_time = to_milliseconds(start)

    linear_time, linear_found = time_searches(linear_search, ids, targets)
    binary_time, binary_found = time_searches(binary_search, sorted_ids, targets)
    dict_time, dict_found = time_searches(dict_search, index, targets)

    return {
        "items": amount,
        "sort": sort_time,
        "index": index_time,
        "linear": linear_time,
        "binary": binary_time,
        "dict": dict_time,
        "found": f"{linear_found}/{binary_found}/{dict_found}",
    }


def show_benchmark():
    print("=== Benchmark: 100 searches, times in milliseconds ===")
    print()
    print(f"{'Items':>7} {'Sort list':>10} {'Build dict':>11} {'Linear':>10} {'Binary':>8} {'Dict':>8} {'Found':>9}")
    for amount in SIZES:
        row = measure(amount)
        print(
            f"{row['items']:>7} {row['sort']:>10.3f} {row['index']:>11.3f} "
            f"{row['linear']:>10.3f} {row['binary']:>8.3f} {row['dict']:>8.3f} {row['found']:>9}"
        )
