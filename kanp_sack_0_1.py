def knapsack01(weight,prices,W):
    n=len(weight)
    items=[]
    for i in range(n):
        ratio=prices[i]/weight[i]
        items.append((ratio,weight[i],prices[i],i))

    items.sort(key=lambda x:x[0],reverse=True)    
    total_profit=0
    selected_items=[]
    for ratio,wt,pr,idx in items:
        if(wt<W):
            selected_items.append(idx)
            total_profit+=pr
            W-=wt
    print("Total profit:",total_profit)
    print("Selected items:",selected_items)               

weight=[4,3,2]
prices=[100,72,48]

W=5 #maximum capacity
knapsack01(weight,prices,W)