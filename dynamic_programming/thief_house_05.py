def house_thief(money):
    
    dp = len(money) * [0]
    dp[0] = money[0]
    dp[1] = max(money[0], money[1])
    
    for i in range(len(money)):
        
        dp[i] = max(dp[i-2]+ money[i], dp[i-1])
        
    return dp[-1]