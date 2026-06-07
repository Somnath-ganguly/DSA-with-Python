# Python program to remove duplicates from an unsorted array

def remove_duplicates(arr):

    # Step 1: Create empty list
    unique = []

    # Step 2: Traverse the array
    for element in arr:

        # Step 3: Check duplicate
        if element not in unique:

            # Step 4: Add unique element
            unique.append(element)

    # Step 5: Return result
    return unique


# Input unsorted array
arr = [4, 2, 5, 2, 7, 4, 8, 5, 1]

# Function call
result = remove_duplicates(arr)

# Output
print("Original Array:", arr)
print("Array after removing duplicates:", result)