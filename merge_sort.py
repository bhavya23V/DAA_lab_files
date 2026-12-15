# def merge_sort(A,B):
#     n1=len(A)
#     n2=len(B)
#     merged=[0]*(n1+n2)
#     i,j,k=0,0,0
#     while(i<n1 and j<n2):
#         if(A[i]<B[j]):
#             merged[k]=A[i]
#             k+=1
#             i+=1
#         else:
#             merged[k]=B[j]
#             k+=1
#             j+=1
#     while(i<n1):
#         merged[k]=A[i]
#         i+=1
#         k+=1
#     while(j<n2):
#         merged[k]=B[j]
#         j+=1
#         k+=1
#     return merged

# A =[1,2,3,4,5]
# B =[6,7,8,9,10]
# print(merge_sort(A,B))

def mergeing(left,right):
    result = []
    i,j=0,0
    while i<len(left) and j<len(right):
        if(left[i]<right[j]):
            result.append(left[i])
            i = i+1
        else:
            result.append(right[j])
            j = j+1
    while i<len(left):
            result.append(left[i])
            i=i+1
    while j<len(right):
            result.append(right[j])
            j=j+1   

    return result
        
def merge_sort(arr):
    if (len(arr)<=1):
        return arr
    mid = len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])

    return mergeing(left,right)        

arr=[8,1,0,3,5]
print(merge_sort(arr))                     