# comparison.py

# Import required libraries
import random
import time
import sys

# Increase recursion limit
# Helps deterministic quicksort handle larger arrays
sys.setrecursionlimit(20000)

# Import sorting algorithms
from quicksort import randomized_quicksort
from quicksort import deterministic_quicksort


# --------------------------------------------------
# GENERATE TEST ARRAYS
# --------------------------------------------------

def generate_arrays(size):

    # Random array
    random_array = [
        random.randint(1, 1000)
        for _ in range(size)
    ]

    # Already sorted array
    sorted_array = sorted(random_array)

    # Reverse sorted array
    reverse_array = sorted_array[::-1]

    # Array with repeated values
    repeated_array = [5] * size

    return (
        random_array,
        sorted_array,
        reverse_array,
        repeated_array
    )


# --------------------------------------------------
# TIME MEASUREMENT FUNCTION
# --------------------------------------------------

def time_algorithm(sort_function, arr):

    # Create copy to avoid modifying original array
    copied = arr.copy()

    # Record start time
    start = time.perf_counter()

    # Execute sorting algorithm
    sort_function(
        copied,
        0,
        len(copied) - 1
    )

    # Record end time
    end = time.perf_counter()

    # Return execution time
    return end - start


# --------------------------------------------------
# EXPERIMENT SETTINGS
# --------------------------------------------------

# Array sizes for testing
sizes = [100, 300, 500]

# Run experiments
for size in sizes:

    print("\n" + "=" * 60)
    print(f"ARRAY SIZE: {size}")
    print("=" * 60)

    arrays = generate_arrays(size)

    names = [
        "Random",
        "Sorted",
        "Reverse Sorted",
        "Repeated"
    ]

    # Test each array type
    for name, arr in zip(names, arrays):

        # Run Randomized Quicksort
        try:

            randomized_time = time_algorithm(
                randomized_quicksort,
                arr
            )

            randomized_result = (
                f"{randomized_time:.6f} sec"
            )

        except RecursionError:

            randomized_result = "Recursion Error"

        # Run Deterministic Quicksort
        try:

            deterministic_time = time_algorithm(
                deterministic_quicksort,
                arr
            )

            deterministic_result = (
                f"{deterministic_time:.6f} sec"
            )

        except RecursionError:

            deterministic_result = "Recursion Error"

        # Display results
        print(
            f"{name:<18}"
            f"Randomized: {randomized_result:<15}"
            f"| Deterministic: {deterministic_result}"
        )