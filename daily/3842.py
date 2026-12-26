class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        out = []
        di = Counter(bulbs)
        print(di)
        for i, j in di.items() :
            if j & 1 :
                out.append(i)
        return sorted(out)