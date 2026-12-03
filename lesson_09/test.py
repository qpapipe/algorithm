from statistics import median
from time import perf_counter
import random


def near_repeat_a(nums, k):
    for i in range(len(nums)):
        for j in range(i + 1, min(i + k + 1, len(nums))):
            if nums[i] == nums[j]:
                return True
    return False


def near_repeat_b(nums, k):
    for i in range(len(nums)):
        if nums[i] in nums[i + 1:i + k + 1]:
            return True
    return False


def near_repeat_c(nums, k):
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False


def near_repeat_d(nums, k):
    window = set()
    for i, x in enumerate(nums):
        if x in window:
            return True
        window.add(x)
        if len(window) > k:
            window.remove(nums[i - k])
    return False


def near_repeat_e(nums, k):
    first = {}
    for i, x in enumerate(nums):
        if x in first and i - first[x] <= k:
            return True
        if x not in first:
            first[x] = i
    return False


def near_repeat_f(nums, k):
    window = set()
    for i, x in enumerate(nums):
        if x in window:
            return True
        window.add(x)
        if i >= k + 1:
            window.remove(nums[i - k - 1])
    return False


def expected(nums, k):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j] and j - i <= k:
                return True
    return False


def measure(func, nums, k):
    times = []
    for _ in range(3):
        start = perf_counter()
        func(nums, k)
        times.append(perf_counter() - start)
    return median(times)


def main():
    assert near_repeat_a([7, 3, 7], 2) is True
    assert near_repeat_a([7, 3, 7], 1) is False
    assert near_repeat_e([1, 2, 1, 1], 1) != expected([1, 2, 1, 1], 1)
    assert near_repeat_f([1, 2, 1], 1) != expected([1, 2, 1], 1)
    print("4 checks passed")

    nums = random.Random(9).sample(range(50_000), 5_000)
    sizes = [10, 100, 1_000, 5_000]
    solutions = [
        ("A", near_repeat_a),
        ("B", near_repeat_b),
        ("C", near_repeat_c),
        ("D", near_repeat_d),
        ("E", near_repeat_e),
        ("F", near_repeat_f),
    ]

    print("n = 5000, повторов нет")
    print("решение       " + "".join(f"k={k:>12}" for k in sizes))
    for name, func in solutions:
        results = [measure(func, nums, k) for k in sizes]
        print(f"{name:<14}" + "".join(f"{value:>12.6f}" for value in results))


if __name__ == "__main__":
    main()
