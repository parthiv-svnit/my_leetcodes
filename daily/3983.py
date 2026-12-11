class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        no_rep = 0
        with_rep = 0

        for c in t:
            next_with_rep = with_rep
            if with_rep < n and s[with_rep] == c:
                next_with_rep = max(next_with_rep, with_rep + 1)
            if no_rep < n:
                next_with_rep = max(next_with_rep, no_rep + 1)

            if no_rep < n and s[no_rep] == c:
                no_rep += 1

            with_rep = next_with_rep
            if with_rep == n:
                return True

        return with_rep == n