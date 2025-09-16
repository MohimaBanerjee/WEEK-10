def minimum_platforms(arr, dep):
    n = len(arr)

    # Sort arrival and departure arrays
    arr.sort()
    dep.sort()

    # platforms_needed: count of platforms at a given time
    # result: stores the final answer
    platforms_needed = 1
    result = 1

    i = 1  # index for next arrival
    j = 0  # index for next departure

    while i < n and j < n:
        # If next train arrives before previous departs, need more platforms
        if arr[i] <= dep[j]:
            platforms_needed += 1
            i += 1
        else:  # If train departs befo
