def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    
    return -1

arr = [2,10,2,34,45]
target = 10

result = linear_search(arr,target)
if(result == -1):
    print("Item missing")
else:
    print(f"found at {result}")