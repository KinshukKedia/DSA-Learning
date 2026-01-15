class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 1. Optimization: If lengths differ, they can't be anagrams
        if len(s) != len(t):
            return False
        
        # 2. Create two empty hash maps (dictionaries)
        countS, countT = {}, {}
        
        # 3. Count every character
        for i in range(len(s)):
            # get(key, 0) means: "Give me the count, or 0 if it doesn't exist yet"
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
            
        # 4. Compare the maps
        return countS == countT