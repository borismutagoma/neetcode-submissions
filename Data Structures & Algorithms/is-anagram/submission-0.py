class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        "Optimal solution run about O(n2 + m2) in time and in space it's O(1) because we are storing"
        d1 = dict()
        d2 = dict()
        for c in s :
            if c in d1 :
                d1[c] += 1
            else:
                d1[c] = 1    

        for c2 in t :
            if c2 in d2 :
                d2[c2] += 1
            else:
                d2[c2] = 1 
        
        return d1 == d2

            

        