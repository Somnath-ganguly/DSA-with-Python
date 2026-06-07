def binary_search(arr,target,low,high):
    if(low<=high):
        mid = (low+high)//2
        if(arr[mid] == target):
            return mid
        elif(arr[mid]<target):
            return(binary_search(arr,target,mid+1,high))
        else:
            return(binary_search(arr,target,low,mid-1))
    
    return -1

arr= [2,4,6,8,10,15]
target = 8
low = 0
high = len(arr)-1

result = binary_search(arr,target,low,high)
if(result == -1):
    print("Item missing")
else:
    print(f"found at {result}")
        
        

