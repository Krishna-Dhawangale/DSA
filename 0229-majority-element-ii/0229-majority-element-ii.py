class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        # l = []
        # n = len(nums)

        # for i in range(n):
        #     if nums[i] in  l:
        #         continue  # Avoid duplicates
        #     count = 0
        #     for j in range(n):
        #         if nums[j] == nums[i]:
        #             count += 1
        #     if count > n // 3:
        #         l.append(nums[i])
        #         if len(l) == 2:
        #             break
        # return l


        counts = Counter(nums)
        majority_num = len(nums) // 3
        result = []

        for num, count in counts.items():
            if count > majority_num:
                result.append(num)

        return result