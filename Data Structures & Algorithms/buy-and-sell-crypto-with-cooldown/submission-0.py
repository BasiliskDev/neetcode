class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[0] * (len(prices)+2) for _ in range(2)]
        for j in range(len(prices)-1, -1, -1):
            for i in range(2):
                if (i == 1):
                    dp[i][j] = max(dp[0][j+2] + prices[j], dp[1][j+1])
                else:
                    dp[i][j] = max(dp[1][j+1] - prices[j], dp[0][j+1])
        return dp[0][0]

        