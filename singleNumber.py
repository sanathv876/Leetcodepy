"""Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space."""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        record = dict()
        for num in nums:
            if num in record:
                record[num] += 1
            else:
                record[num] = 1



        for k ,v in record.items():
            if v == 1:
                return k
        return nums[0]


nums = [-336,513,-560,-481,-174,101,-997,40,-527,-784,-283,-336,513,-560,-481,-174,101,-997,40,-527,-784,-283,354]
s = Solution()
print(s.singleNumber(nums))