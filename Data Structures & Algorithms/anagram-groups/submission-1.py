from collections import Counter, defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        # print(f"d: {d}")
        for word in strs:
            c = Counter(word)
            # print(f"c: {c}")
            i = c.items()
            # print(f"i: {i}")
            fs = frozenset(i)
            # print(f"fs: {fs}")
            d[fs].append(word)
        # print(f"d: {d}")
        # print(f"dv: {d.values()}")
        # print(f"ldv: {list(d.values())}")
        return list(d.values())