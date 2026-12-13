class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """Optimal solution have a Dictionnary that store key as count of each 
        caracter of a string and if we have the same count that mean we have that
        particular string is anagram of the string we previous added to the dictionnary
        """

        res = defaultdict(list) # we use a default dict so we can init our val at empty array
        for s in strs :
            count = [0] * 26 # 0 for a 1 for b ...
            for c in s :
                count[ord(c) - ord("a")] += 1 # we use the asci val to index our list
            
            res[tuple(count)].append(s)
        
        return list(res.values())
        
