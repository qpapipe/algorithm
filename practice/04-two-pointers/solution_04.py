def min_boats(weights, limit):
    arr = sorted(weights)
    left = 0
    right = len(arr) - 1
    boats = 0

    while left <= right:
        if arr[left] + arr[right] <= limit:
            left += 1
        right -= 1
        boats += 1

    return boats


def even_first(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        while left < right and nums[left] % 2 == 0:
            left += 1
        while left < right and nums[right] % 2 != 0:
            right -= 1

        if left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


weights = [3, 5, 3, 4]
assert min_boats(weights, 5) == 4
assert min_boats([], 100) == 0
assert min_boats([3, 2, 2, 1], 3) == 3
assert weights == [3, 5, 3, 4]

nums = [3, 1, 2, 4]
result = even_first(nums)
assert result is None
assert sorted(nums) == [1, 2, 3, 4]
assert [x % 2 for x in nums] == sorted(x % 2 for x in nums)

print("Лодки:", min_boats([3, 5, 3, 4], 5))
print("Сначала чётные:", nums)
print("6 проверок пройдены")
