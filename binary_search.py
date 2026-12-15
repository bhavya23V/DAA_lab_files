def binary_search(arr,low,high,key):
    n = len(arr)
    if(low>high):
        return -1
    mid = (low+high)//2
    if(arr[mid]==key):
        return mid
    elif(key>arr[mid]):
        return binary_search(arr,mid+1,high,key)
    else:
        return binary_search(arr,low,mid-1,key)

key = 7
arr = [1,3,6,8,9]
result = binary_search(arr,0,len(arr)-1,key)
if(result==-1):
    print("element not found")
else:
    print("element found at index : ",result)       
