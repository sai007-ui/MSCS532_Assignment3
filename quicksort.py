# quicksort.py

# Import random module for selecting random pivots
import random


# --------------------------------------------------
# RANDOMIZED QUICKSORT
# --------------------------------------------------

# Randomized partition function
# Chooses a pivot randomly and partitions the array
def randomized_partition(arr, low, high):

    # Select random pivot index
    pivot_index = random.randint(low, high)

    # Move pivot to end of array
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    # Pivot value
    pivot = arr[high]

    # Index of smaller element
    i = low - 1

    # Compare each element with pivot
    for j in range(low, high):

        if arr[j] <= pivot:
            i += 1

            # Swap smaller element into correct position
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in correct sorted position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# Randomized Quicksort function
def randomized_quicksort(arr, low, high):

    # Continue only if subarray has more than one element
    if low < high:

        # Partition array
        pi = randomized_partition(arr, low, high)

        # Sort left partition
        randomized_quicksort(arr, low, pi - 1)

        # Sort right partition
        randomized_quicksort(arr, pi + 1, high)

    return arr


# --------------------------------------------------
# DETERMINISTIC QUICKSORT
# Uses FIRST ELEMENT as pivot
# --------------------------------------------------

# Deterministic partition function
def deterministic_partition(arr, low, high):

    # First element used as pivot
    pivot = arr[low]

    # Boundary for smaller elements
    i = low + 1

    # Compare remaining elements with pivot
    for j in range(low + 1, high + 1):

        if arr[j] < pivot:

            # Swap smaller element forward
            arr[i], arr[j] = arr[j], arr[i]

            i += 1

    # Put pivot in final sorted position
    arr[low], arr[i - 1] = arr[i - 1], arr[low]

    return i - 1


# Deterministic Quicksort function
def deterministic_quicksort(arr, low, high):

    if low < high:

        # Partition array
        pi = deterministic_partition(arr, low, high)

        # Sort left partition
        deterministic_quicksort(arr, low, pi - 1)

        # Sort right partition
        deterministic_quicksort(arr, pi + 1, high)

    return arr


# --------------------------------------------------
# TEST PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    sample = [9, 3, 7, 1, 5, 8, 2]

    print("Original Array:")
    print(sample)

    print("\nRandomized Quicksort Result:")
    print(
        randomized_quicksort(
            sample.copy(),
            0,
            len(sample) - 1
        )
    )

    print("\nDeterministic Quicksort Result:")
    print(
        deterministic_quicksort(
            sample.copy(),
            0,
            len(sample) - 1
        )
    )