from collections import Counter

def top_k_frequent(arr, k):
    # Count frequency of each element
    freq = Counter(arr)
    
    # Sort elements by frequency (descending) and by element value (descending)
    sorted_elements = sorted(freq.items(), key=lambda x: (x[1], x[0]), reverse=True)
    
    # Extract the top k elements
    result = [element for element, count in sorted_elements[:k]]
    return result

# Example usage:
arr1 = [3, 1, 4, 4, 5, 2, 6, 1]
k1 = 2
print(top_k_frequent(arr1, k1))  # Output: [4, 1]

arr2 = [7, 10, 11, 5, 2, 5, 5, 7, 11, 8, 9]
k2 = 4
print(top_k_frequent(arr2, k2))  # Output: [5, 11, 7, 10]
