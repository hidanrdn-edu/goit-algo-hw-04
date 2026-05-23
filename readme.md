## Task 3
Selected benchmark results for 5000 items:

| Dataset | Merge sort | Insertion sort | Timsort |
| --- | ---: | ---: | ---: |
| random | 0.007503 | 0.376297 | 0.000330 |
| sorted | 0.005170 | 0.000371 | 0.000018 |
| reversed | 0.005310 | 0.734288 | 0.000021 |
| nearly sorted | 0.006657 | 0.045771 | 0.000097 |

## Conclusions

1. Insertion sort is only competitive on already sorted or almost sorted arrays. On 5000 random items it took 0.376297 s, and on reversed input it took 0.734288 s.
2. Merge sort stayed in the same general range across all datasets.
3. Timsort was the fastest algorithm in every measured case. On 5000 sorted items it completed in 0.000018 s, and on 5000 random items it still stayed far ahead of the other algorithms.
4. The data confirms why Python's built-in sorting tools are usually preferred in practice: they are adaptive and combine the strengths of merge sort and insertion sort.