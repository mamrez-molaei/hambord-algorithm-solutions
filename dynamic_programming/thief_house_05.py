def house_thief(money):
    
    if len(money) == 0:
        return []

    if len(money) == 1:
        return [0]
    
    dp = len(money) * [0]

    dp[0] = money[0]
    dp[1] = max(money[0], money[1])

    for i in range(len(money)):   
        dp[i] = max(dp[i-2]+ money[i], dp[i-1])
                
    result = []
    i = len(money) - 1
    
    #collect index of house 
    while i >= 0:
        
        if i == 0:
            result.append(0)
            break
        
        if dp[i] != dp[i - 1]:
            result.append(i)
            i -= 2
        else:
            i -= 1

            
    return result[::-1]
