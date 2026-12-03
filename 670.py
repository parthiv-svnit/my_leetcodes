class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))
        last_index = {int(d): i for i, d in enumerate(digits)}
        for i, d in enumerate(digits):
            current = int(d)
            for larger in range(9, current, -1):
                if last_index.get(larger, -1) > i:
                    swap_idx = last_index[larger]
                    digits[i], digits[swap_idx] = digits[swap_idx], digits[i]
                    return int("".join(digits))    
        return num