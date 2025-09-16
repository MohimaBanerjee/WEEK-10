def job_scheduling(deadline, profit):
    n = len(deadline)
    # Pair jobs as (profit, deadline)
    jobs = list(zip(profit, deadline))
    # Sort jobs by profit in descending order
    jobs.sort(key=lambda x: x[0], reverse=True)
    
    max_deadline = max(deadline)
    # Initialize time slots, 0 means free
    slots = [0] * (max_deadline + 1)
    
    count_jobs = 0
    total_profit = 0
    
    for p, d in jobs:
        # Find a free slot for this job, starting from min(d, max_deadline) down to 1
        for slot in range(min(d, max_deadline), 0, -1):
            if slots[slot] == 0:
                slots[slot] = 1  # Mark slot as occupied
                count_jobs += 1
                total_profit += p
                break
    
    return [count_jobs, total_profit]

# Example usage:
deadline1 = [4, 1, 1, 1]
profit1 = [20, 10, 40, 30]
print(job_scheduling(deadline1, profit1))  # Output: [2, 60]

deadline2 = [2, 1, 2, 1, 1]
profit2 = [100, 19, 27, 25, 15]
print(job_scheduling(deadline2, profit2))  # Output: [2, 127]

deadline3 = [3, 1, 2, 2]
profit3 = [50, 10, 20, 30]
print(job_scheduling(deadline3, profit3))  # Output: [3, 100]
