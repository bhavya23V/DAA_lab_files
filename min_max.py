def minmax(arr):
    if (len(arr))==1:
        return (arr[0],arr[0])
    
    mid = len(arr)//2
    min1,max1 = minmax(arr[:mid])
    min2,max2 = minmax(arr[mid:])

    if min1<min2:
        find_min = min1
    else:
        find_min = min2
    if max1>max2:
        find_max = max1
    else:
        find_max = max2

    return find_min,find_max

arr = [1,2,3,4,5]
print(minmax(arr))              
