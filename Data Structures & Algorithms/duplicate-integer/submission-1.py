class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        "optimal solution O(n) in space and time or use a set"
        seen = set()
        for elem in nums:
            if (elem in seen) :
                return True
            
            seen.add(elem)
        return False 