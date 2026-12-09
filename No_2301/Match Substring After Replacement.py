class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n1, n2 = len(s), len(sub)
        if n2 > n1:
            return False

        replace = defaultdict(set)
        for old, new in mappings:
            replace[old].add(new)

        for i in range(n1 - n2 + 1):
            matched = True
            for j in range(n2):
                target = s[i + j]
                src = sub[j]
                if target != src and target not in replace[src]:
                    matched = False
                    break
            if matched:
                return True

        return False