def Binary_Search(nums,key):
    low = 0
    high = len(nums)-1

    while low <= high:
        mid = (low+high)//2

        if nums[mid] == key:
            return mid
        elif nums[mid] < key:
            low = mid+1
        else:
            high = mid-1

    return -1


nums = list(map(int,input("Enter sorted elements: ").split()))

key = int(input("Enter element to search: "))

result = Binary_Search(nums,key)

print("Search result:",result)