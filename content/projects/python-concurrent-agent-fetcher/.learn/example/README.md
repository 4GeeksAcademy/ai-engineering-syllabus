# Slow Weather Stations (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-concurrent-agent-fetcher`. It uses the same ideas in a different story: several waits, one that takes too long, and a limit. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A mountain refuge asks four weather stations for the temperature before it opens the route. One of them almost never answers in time.

### Scope note

This is smaller than the student project, on purpose:

- 4 stations instead of 20.
- `asyncio.sleep` instead of real requests, so there is no server and no httpx.
- `asyncio.timeout` instead of the timeout of httpx.

---

## What to build

```python
import asyncio
from time import perf_counter

STATIONS = {"North": 0.3, "Lake": 0.2, "Summit": 3, "Valley": 0.4}


async def read_station(name, delay):
    try:
        async with asyncio.timeout(1):
            await asyncio.sleep(delay)
            return f"{name}: ok"
    except TimeoutError:
        return f"{name}: no answer"


async def main():
    start = perf_counter()
    for name, delay in STATIONS.items():
        print(await read_station(name, delay))
    print(f"One by one: {perf_counter() - start:.1f} s")

    start = perf_counter()
    results = await asyncio.gather(*[read_station(name, delay) for name, delay in STATIONS.items()])
    print(results)
    print(f"All at once: {perf_counter() - start:.1f} s")


asyncio.run(main())
```

- [ ] Ask the group to predict both times before you run it
- [ ] Remove the `try/except` and run it again: one slow station loses the other answers
- [ ] Add a `Semaphore(2)` and predict the new time

Suggested pace: 8 minutes for one by one, 12 for `gather` and the timeout, 10 for the limit and questions.

---

## Verify together

```text
North: ok
Lake: ok
Summit: no answer
Valley: ok
One by one: 1.9 s
['North: ok', 'Lake: ok', 'Summit: no answer', 'Valley: ok']
All at once: 1.0 s
```

- [ ] One by one is the sum of the waits: 0.3 + 0.2 + 1 + 0.4
- [ ] All at once is the longest wait

---

## Discussion questions

1. Why does the concurrent version take 1 second and not 0.4?
2. What changes if the timeout is outside `read_station`?
3. Why would you limit the requests, if without a limit it is faster?
