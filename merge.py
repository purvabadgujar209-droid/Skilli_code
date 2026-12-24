def merge_sort(arr):
    mid=len(arr)//2
    if len(arr)<=1:
        return arr
    left_hand=merge_sort(arr[:mid])
    right_hand=merge_sort(arr[mid:])
    return merge(left_hand,right_hand)
def merge(left,right):
    i=j=0
    result=[]
    while i<len(left) and j<len(right):
        if  left[i]<=right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1
    while i <len(left):
        result.append(left[i])
        i=i+1
    while j<len(right):
        result.append(right[j])
        j=j+1   
    return result
arr=list(map(int,input("enter the elements").split()))
print("ogg",arr)
print("sorted",merge_sort(arr))