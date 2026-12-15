def knapsack_frac(weight,prices,W):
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
            selected_items.append((idx,1))
            total_profit+=pr
            W-=wt
        else:
            frac=W/wt
            total_profit+=(pr*frac)
            selected_items.append((idx,frac))
            W=0
            break
              
    print("Total profit:",total_profit)
    print("Selected items:",selected_items)               

weight=[10,30,25,60,90,140]
prices=[60,30,100,250,180,520]

W=100 #maximum capacity
knapsack_frac(weight,prices,W)