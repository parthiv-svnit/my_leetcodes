class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1 :
            return 0
        temp0 = nums[0]
        temp1 = sum(nums[1:])
        out1 = abs(temp0 - temp1 // (n - 1))
        out = out1
        ans = 0
        for i in range(n - 2) :
            temp0 = temp0 + nums[i + 1]
            temp1 = temp1 - nums[i + 1]
            out1 = abs((temp0 // (i + 2)) - (temp1 // (n - i - 2)))
            # print(i + 1, out1)
            if out1 < out :
                out = out1
                ans = i + 1
        out1 = sum(nums) // n
        if out1 < out :
            out = out1
            ans = n - 1
        return ans