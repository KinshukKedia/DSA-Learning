from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # This tells Python: "If a key doesn't exist, create it with an empty list []"
        word_map = defaultdict(list)

        for s in strs:
            # Sort the word to use as a key
            s_sort = "".join(sorted(s))
            # No 'if' check needed! Just append.
            word_map[s_sort].append(s)

        # word_map.values() gives exactly what the problem asks for
        return list(word_map.values())