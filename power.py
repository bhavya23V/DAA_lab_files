# #O(n)
# def power(x,n):
#     if n==0:
#         return 1
#     elif n%2==0:
#         return power(x,n//2)*power(x,n//2)
#     else:
#         return x*power(x,n//2)*power(x,n//2)

# x = 2
# n = 8
# print(power(x,n))

#O(logn)
def power(x,n):
    if n==0:
        return 1
    temp = power(x,n//2)
    if n%2==0:
        return temp*temp
    else:
        return x*temp*temp
    

x = 2
n = -9
if n<0:
    print(1/power(x,-1*n))
else:
    print(power(x,n))   




#O(n)-recursion
