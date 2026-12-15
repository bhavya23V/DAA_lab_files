def bubble_sort(arr):
    n = len(arr)
   
    for i in range(0,n):
        for j in range(0,n-1):
            if(arr[j]>arr[j+1]):
                (arr[j],arr[j+1])=(arr[j+1],arr[j])
                  
arr=[4,3,1,6,8,0,2,5]
bubble_sort(arr)
print(arr)    