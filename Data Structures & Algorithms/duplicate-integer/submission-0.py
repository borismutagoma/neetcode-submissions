class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        "optimal solution O(n) in space and time or use a set"
        seen = set()
        for i in range (0,len(nums)):
            if (nums[i] in seen) :
                return True
            
            seen.add(nums[i])
        return False 