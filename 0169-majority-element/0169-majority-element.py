class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = Counter(nums)
        majority_count = len(nums) // 2

        for num, count in counts.items():
            if count > majority_count:
                return num

        return -1