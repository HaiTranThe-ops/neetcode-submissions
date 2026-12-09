class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct = {}
        for num in nums:
            if num not in dct:
                dct[num] = 1
            else:
                dct[num] += 1

        sort_lst = sorted(list(dct.items()),key = lambda x: x[1])
        result = []
        while k > 0:
            a = sort_lst.pop()
            result.append(a[0])
            k -= 1

        return result

