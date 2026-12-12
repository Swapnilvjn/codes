# profit analysis

pnl = [-2,3,4,3,-4,3,2,3]
k = 6

def getMaxProfit(pnl, k):
    profit_dict = {}
    max_profit = 0
    n = len(pnl)
    if n < 2 and k < 2:
        return max_profit
    
    for _ in range(0, k, 2):
        if pnl:
            if len(pnl) >= 2 :
                a, b = pnl.pop(0), pnl.pop(0)
                profit_dict[(a, b)] = a + b
    profit_dict = sorted(profit_dict, key=lambda x:profit_dict[x])

    a, b  = profit_dict[-2], profit_dict[-1]
    max_profit = sum([x for x in a + b])
    return max_profit

print(getMaxProfit(pnl, k))
