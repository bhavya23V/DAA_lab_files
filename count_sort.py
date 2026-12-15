def count_sort(arr):
    max_element = max(arr)
    count_array = [0]*(max_element+1)
    for num in arr:
        count_array[num]+=1

    #reconstruct    
    index = 0
    for i in range(len(count_array)):
        while(count_array[i]>0):
            arr[index] = i
            index +=1
            count_array[i] -=1
    return arr       

arr = [3,6,3,9,6,3,7,9,9,4,0,8]
count_sort(arr)
print(arr)