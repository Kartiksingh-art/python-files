def bubble_sort(l):
    for i in range(0,len(l)):
        for j in range(0,len(l)-i-1):
            if l[j]>l[j+1]:
                l[j],l[j+1],l[j]
    return l 

bubble_sort([2,3,4,1])
print(bubble_sort)

def chk_pali(n):
    temp=n
    rev=0
    while n>0:
        id = n%10
        rev=rev*10+id
        n=n/10
    if rev==temp:
        return True
    return False
