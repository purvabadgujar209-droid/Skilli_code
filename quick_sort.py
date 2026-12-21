def partiton(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    
    while i<=j:
        while i <=high and arr[i]<=pivot:
            i=i+1
        while j>low and arr[j]>pivot:
            j=j-1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
            i=i+1
            j=j-1
            
    arr[low],arr[j]=arr[j],arr[low]
    return j 
def quick(arr,low,high):
    if low<high:
        
        p=partiton(arr,low,high)
        quick(arr,low,p-1)
        quick(arr,p+1,high)
        
arr=[23,12,76,56,9,80,45,33]
print("Before sorting",arr)
quick(arr,0,len(arr)-1)
print("After sorting",arr)                       
            