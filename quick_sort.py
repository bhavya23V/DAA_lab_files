#in place algo

def quicksort(arr,low,high):
    #divide
    if low<high:
        pi=partition(arr,low,high)  #find the position of pivot
        quicksort(arr,low,pi-1)
        quicksort(arr,pi+1,high)

def partition(arr,low,high):
    #finding the position of pivot element : CONQUER
    pivot = arr[high]
    left=low
    right=high-1

    while left <= right:

        while left<=right and arr[left]<=pivot:
            left +=1
        while left<=right and arr[right]>=pivot:
            right-=1
        if left<right:
            arr[left],arr[right]=arr[right],arr[left]
    arr[left],arr[high]=arr[high],arr[left]        
    return left

arr = [10,4,0,3,8]
quicksort(arr,0,len(arr)-1)
print(arr)

# def quick_sort(arr):
#     if len(arr)==1:
#         return arr

#     pivot = arr[(len(arr)//2)]

#     left = [x for x in arr if x < pivot]
#     middle = [x for x in arr if x == pivot]
#     right = [x for x in arr if x > pivot]
    
#     return quick_sort(left)+middle+quick_sort(right)

# arr = [1,9,3,0,5]
# print(quick_sort(arr))


