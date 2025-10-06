def two_sum(nums: list[int], target: int) -> list[int]:
    idx = {}
    for i, v in enumerate(nums):
        j = idx.get(target - v)
        if j is not None:
            return [j, i]
        idx[v] = i
    return []
