class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        di = Counter(arr)
        print(di)
        temp = 0
        for i in di :
            if di[i] == 1 :
                temp += 1
            if temp == k :
                return i
        return ""