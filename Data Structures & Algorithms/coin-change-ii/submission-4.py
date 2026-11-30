class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        dp = [[0] * (amount+1) for _ in range(len(coins)+1)]
        dp[len(coins)][0] = 1
        for i in range(len(coins)-1, -1, -1):
            for j in range(amount+1):
                if (j - coins[i] >= 0):
                    stay = dp[i][j - coins[i]]
                else:
                    stay = 0
                go = dp[i+1][j]
                dp[i][j] = stay + go
        return dp[0][amount]