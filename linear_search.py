def linear_search(key,arr):
    n = len(arr)
    for i in range(0,n):
        if(arr[i]==key):
            return i
    return -1

key = 5
arr = [1,6,3,8,9]
result = linear_search(key,arr)
if(result==-1):
    print("Element not found")
else:
    print("Element found at index : ",result)   

