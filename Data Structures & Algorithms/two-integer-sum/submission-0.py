class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        """
        brut solution : O(n^2)
        for i in range (0,len(nums)):
            for j in range (i + 1,len(nums)):
                if (nums[i] + nums[j] == target):
                    res.append(i)
                    res.append(j)
                    return res
        """
        seen = {}
        for i in range (0,len(nums)):
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement],i]

            seen[nums[i]] = i