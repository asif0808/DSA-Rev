def MaxProfit(prices):
    max_profit=0
    n=len(prices)
    for i in range(n):
        for j in range(i+1,n):
            max_profit=max(max_profit,prices[j]-prices[i])
    return max_profit
print(MaxProfit([7,1,5,3,6,4]))