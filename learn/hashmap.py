class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hasmap={}
        for i in range (0, len(nums)):
            if target - nums[i] in hasmap:
                return [hasmap[target - nums[i]],i]
            else:
                hasmap[nums[i]] = i

sol = Solution()
x= sol.twoSum([1,4,5,6,7],6)
print(x)