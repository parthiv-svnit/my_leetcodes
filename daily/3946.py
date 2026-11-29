class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        min_price = min(price for _, price in items)
        
        gains = []
        for i in range(n):
            f_i, p_i = items[i]
            free_count = 0
            for j in range(n):
                if i != j:
                    f_j, _ = items[j]
                    if f_j % f_i == 0:
                        free_count += 1
            gains.append((p_i, 1 + free_count))

        dp = [-1] * (budget + 1)
        dp[0] = 0
        
        for price, value in gains:
            for w in range(budget, price - 1, -1):
                if dp[w - price] != -1:
                    dp[w] = max(dp[w], dp[w - price] + value)
                    
        max_total = 0
        for w in range(budget + 1):
            if dp[w] != -1:
                leftover = budget - w
                extra_items = leftover // min_price
                max_total = max(max_total, dp[w] + extra_items)
                
        return max_total