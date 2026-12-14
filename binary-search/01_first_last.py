def range_target(nums, target):
    
    left = 0
    right = len(nums) - 1
    first = -1
    
    #finding first target index
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            first = mid
            right = mid -1
            
        elif nums[mid] < target:
            left = mid + 1
            
        elif nums[mid] > target:
            right = mid -1
            
    #if target doesn't exist
    if first == -1:
        return [-1,-1]

    #finding last target index
    left = 0
    right = len(nums) - 1
    last = -1
    
    while left <= right:
        mid = (left + right) //2
        
        if nums[mid] == target:
            last = mid
            left = mid + 1
        
        elif nums[mid] < target:
            left = mid + 1
        
        elif nums[mid] > target:
            right = mid -1
                    
    return [first, last]
