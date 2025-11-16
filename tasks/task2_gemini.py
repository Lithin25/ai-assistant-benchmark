def sum_list(nums: list[int]) -> int:
    """
    Computes the sum of all integers in the provided list.
    """
    total = 0
    for num in nums:
        total += num
    return total
