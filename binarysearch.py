class Solution:
    def search(self, nums: list[int], target: int) -> int:
        middle = len(nums) // 2
        if len(nums) == 1 and nums[0] != target:
            return -1
        elif target == nums[middle]:
            return middle
        elif target < nums[middle]:
            left = nums[:middle]
            return middle + self.search(left,target)
        else:
            right = nums[middle:]
            return middle + self.search(right,target)




s = Solution()
nums = [2,5]
target = 2
print(s.search(nums,target))
