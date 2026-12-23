class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = defaultdict(list)
        for s in strs:
            # print(f"s: {s}")
            # print(f"ss: {sorted(s)}")
            # print(f"ts: {tuple(sorted(s))}")
            st = tuple(sorted(s))
            l[st].append(s)
        return list(l.values())

        