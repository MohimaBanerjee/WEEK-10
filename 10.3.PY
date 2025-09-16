def largest_rectangle_area(heights):
    stack = []
    max_area = 0
    heights.append(0)  # Append a zero height to flush out remaining bars in stack
    
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # If stack is empty, width is i, else width is i - stack[-1] - 1
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    heights.pop()  # Remove the appended zero
    return max_area

def maximal_rectangle(mat):
    if not mat or not mat[0]:
        return 0
    
    n_cols = len(mat[0])
    heights = [0] * n_cols
    max_area = 0
    
    for row in mat:
        for i in range(n_cols):
            # Update the running count of consecutive 1's in column i
            if row[i] == 1:
                heights[i] += 1
            else:
                heights[i] = 0
        
        # Calculate max rectangle area for this histogram
        max_area = max(max_area, largest_rectangle_area(heights))
    
    return max_area

# Example usage:
mat1 = [
    [0, 1, 1, 0],
    [1, 1, 1, 1],
    [1, 1, 1, 1],
    [1, 1, 0, 0]
]
print(maximal_rectangle(mat1))  # Output: 8

mat2 = [
    [0, 1, 1],
    [1, 1, 1],
    [0, 1, 1]
]
print(maximal_rectangle(mat2))  # Output: 6