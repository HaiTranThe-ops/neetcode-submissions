class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_lst = []
        for num in nums:
            if num not in new_lst:
                new_lst.append(num)
            else:
                return True
        return False