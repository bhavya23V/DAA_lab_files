def mincoins(coins,n,target):

    if target == 0:
        return 0
    if target <= 0:
        return 9999
    if n<=0 and target>0:
        return 9999
    
    return min(1+mincoins(coins,n,target-coins[n-1]),mincoins(coins,n-1,target))

coins = [2,3]
target = 7
print(mincoins(coins,len(coins),target))