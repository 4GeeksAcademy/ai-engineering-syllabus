# Sorted ID Lookup Tool - Reference Solution

Five modules that cover every requirement in the project README, using only functions, modules, collections, files, sorting and searching:

- [`loader.py`](./loader.py): records sorted by ID
- [`search.py`](./search.py): linear, binary and dictionary
- [`make_ids.py`](./make_ids.py): IDs for the benchmark, given to the students
- [`benchmark.py`](./benchmark.py): times and table
- [`main.py`](./main.py): lookup and then benchmark

To run it, copy these files to a project created from `python-hello`, add [`data/incidents_clean.json`](../../data/incidents_clean.json) in its `data` folder, and run `uv run main.py`.

## Example of a table and conclusion

```text
=== Benchmark: 100 searches, times in milliseconds ===

  Items  Sort list  Build dict     Linear   Binary     Dict     Found
   1000      0.287       0.155      2.817    0.119    0.016  50/50/50
 100000     55.986      39.826    859.855    0.255    0.031  50/50/50
```

> For 100,000 tickets I recommend the dictionary: its 100 searches took 0.031 ms, against 859.855 ms for the linear search, and building it took 39.826 ms, only once.

Binary search is also a good answer if the student supports it with the table, for example because the list must be sorted for other reasons.

## Key decisions

- **The same 100 searches for the three strategies**, half of them missing. A missing ID is the worst case of the linear search.
- **The time to get ready is separate.** For a single search, sorting or building the dictionary costs more than going through the list.
- **The IDs are shuffled.** They are created in order, and Python sorts a sorted list much faster.
- **`time_searches` receives the function to measure**, so the three are measured in the same way.
- **`-1` means not found.** It must be checked, because `records[-1]` is the last record.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The program never ends | `low = middle` or `high = middle` in the binary search |
| The last ID is not found | `while low < high` instead of `<=` |
| A missing ID shows the last ticket | `-1` was used as a position |
| Binary finds fewer than 50 | It received the list that is not sorted |
| Binary looks slow | The list is sorted again in each search |

## Reviewing a different solution

Accept a dictionary that contains the records instead of the positions, other layouts for the table, and `bisect` as an extra comparison. Don't evaluate the exact times: check that the three strategies find the same and that the conclusion uses a number of the table.
