class Solution:
    def secondHighest(self, s: str) -> int:
        o = -1
        out = -1
        for i in s :
            if not ('a' <= i <= 'z') : 
                print(i)
                if int(i) > o :
                    out = o
                    o = int(i)
                elif int(i) < o :
                    out = max(out, int(i))
        return out