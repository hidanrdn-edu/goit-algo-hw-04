from __future__ import annotations

import argparse
import random
import timeit
from dataclasses import dataclass
from typing import Callable, Iterable


Sorter = Callable[[list[int]], list[int]]


def merge_sort(values: list[int]) -> list[int]:
	if len(values) <= 1:
		return values[:]

	middle = len(values) // 2
	left = merge_sort(values[:middle])
	right = merge_sort(values[middle:])
	return merge(left, right)


def merge(left: list[int], right: list[int]) -> list[int]:
	merged: list[int] = []
	left_index = 0
	right_index = 0

	while left_index < len(left) and right_index < len(right):
		if left[left_index] <= right[right_index]:
			merged.append(left[left_index])
			left_index += 1
		else:
			merged.append(right[right_index])
			right_index += 1

	merged.extend(left[left_index:])
	merged.extend(right[right_index:])
	return merged


def insertion_sort(values: list[int]) -> list[int]:
	result = values[:]

	for index in range(1, len(result)):
		current_value = result[index]
		position = index - 1

		while position >= 0 and result[position] > current_value:
			result[position + 1] = result[position]
			position -= 1

		result[position + 1] = current_value

	return result


def timsort(values: list[int]) -> list[int]:
	return sorted(values)


@dataclass(frozen=True)
class BenchmarkCase:
	name: str
	data: list[int]


def build_datasets(size: int, seed: int) -> list[BenchmarkCase]:
	rng = random.Random(seed)
	random_data = [rng.randint(0, size * 10) for _ in range(size)]
	sorted_data = list(range(size))
	reversed_data = list(range(size, 0, -1))

	nearly_sorted_data = list(range(size))
	swaps = max(1, size // 20)
	for _ in range(swaps):
		first = rng.randrange(size)
		second = rng.randrange(size)
		nearly_sorted_data[first], nearly_sorted_data[second] = (
			nearly_sorted_data[second],
			nearly_sorted_data[first],
		)

	return [
		BenchmarkCase("random", random_data),
		BenchmarkCase("sorted", sorted_data),
		BenchmarkCase("reversed", reversed_data),
		BenchmarkCase("nearly_sorted", nearly_sorted_data),
	]


def benchmark(sorter: Sorter, data: list[int], repeat: int = 3, number: int = 1) -> float:
	timer = timeit.Timer(lambda: sorter(data))
	runs = timer.repeat(repeat=repeat, number=number)
	return min(runs) / number


def run_benchmarks(sizes: Iterable[int]) -> dict[int, dict[str, dict[str, float]]]:
	algorithms: dict[str, Sorter] = {
		"merge_sort": merge_sort,
		"insertion_sort": insertion_sort,
		"timsort": timsort,
	}

	results: dict[int, dict[str, dict[str, float]]] = {}

	for size in sizes:
		dataset_results: dict[str, dict[str, float]] = {}
		for case in build_datasets(size, seed=size):
			algorithm_results: dict[str, float] = {}
			for algorithm_name, algorithm in algorithms.items():
				algorithm_results[algorithm_name] = benchmark(algorithm, case.data)
			dataset_results[case.name] = algorithm_results
		results[size] = dataset_results

	return results


def format_results(results: dict[int, dict[str, dict[str, float]]]) -> str:
	lines = ["Benchmark results (seconds per run):"]
	for size, datasets in results.items():
		lines.append(f"\nSize: {size}")
		for dataset_name, timings in datasets.items():
			parts = [f"{name}={timing:.6f}" for name, timing in timings.items()]
			lines.append(f"  {dataset_name}: " + ", ".join(parts))
	return "\n".join(lines)


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Compare merge sort, insertion sort and Timsort.")
	parser.add_argument(
		"--sizes",
		nargs="*",
		type=int,
		default=[100, 1000, 5000],
		help="Input sizes to benchmark (default: 100 1000 5000)",
	)
	return parser.parse_args()


def main() -> None:
	args = parse_args()
	results = run_benchmarks(args.sizes)
	print(format_results(results))


if __name__ == "__main__":
	main()
