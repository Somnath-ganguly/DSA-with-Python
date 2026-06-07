def remove_duplicates(arr):

    # Step 1: Create list for unique elements
    unique = []

    # Step 2: Add first element
    unique.append(arr[0])

    # Step 3: Traverse the array
    for i in range(1, len(arr)):

        # Step 4: Compare with previous element
        if arr[i] != arr[i - 1]:

            # Step 5: Add unique element
            unique.append(arr[i])

    # Step 6: Return result
    return unique


# Input array
arr = [1, 1, 2, 2, 3, 4, 4, 5]

# Function call
result = remove_duplicates(arr)

# Output
print("Original Array:", arr)
print("Array after removing duplicates:", result)