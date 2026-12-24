def Bubble_Sort(nums):
    n = len(nums)

    for i in range(n):
        isSwap = False

        for j in range(n-i-1):
            if nums[j] > nums[j+1]:
                temp = nums[j]
                nums[j] = nums[j+1]
                nums[j+1] = temp
                isSwap = True

        if not isSwap:
            break

    return nums


nums = list(map(int,input("Enter elements: ").split()))

print("Sorted array:", Bubble_Sort(nums))