class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict1 = {}
        for n in nums:
            if n in dict1:
                return True
            else:
                dict1[n]=1

        return False