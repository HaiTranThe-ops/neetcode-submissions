class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            comple = target - nums[i]
            remaining = nums[:i] + nums[i+1:]
            if comple in remaining:
                pos = remaining.index(comple)
                return [i,pos+1]