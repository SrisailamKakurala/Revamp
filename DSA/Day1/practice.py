# 1.  Find the frequency of every element without using Counter.
# x = [1,2,2,1,3]
# freq = {}
# for num in x:
#   freq[num] = freq.get(num, 0) + 1

# print(freq)

# 2.  Find the first element that appears only once.
# from collections import Counter
# x = [1,4,2,2,1,3]
# freq = Counter(x)
# for key, value in freq.items():
#   if value == 1:
#     print(key)
#     exit()

# 3.  Remove duplicates while preserving the original order.
# from collections import Counter
# x = [1,4,2,2,1,3]
# freq = Counter(x)
# unique = []
# for num in freq.keys():
#   unique.append(num)
# print(unique)

# 4.  Find the second-largest distinct element.
# from collections import Counter
# x = [1,4,2,2,1,3,7]
# freq = Counter(x)
# d = []
# for key, val in freq.items():
#   if val == 1:
#     d.append(key)
# d.sort()
# print(d[-2])

# or 

# Approach: maintain two variables, largest and second_largest.
# if num > largest:
#       second = largest
#       largest = num
# elif largest > num > second:
#       second = num

# 5.  Find the most frequent element.
# from collections import Counter
# x = [1,4,2,2,1,3,7,1]
# freq = Counter(x)
# d = []
# for k, val in freq.items():
#     d.append([k, val])
# d.sort(key= lambda x: x[1])
# print(d[-1][0])



# Level 1 — Warm-up

# Q1. Second-largest distinct element
# Given an integer array, return the second-largest distinct element.
# Input:  [10, 5, 20, 8, 20]
# Output: 10

# from collections import Counter
# x = [1,4,2,2,1,3,7]
# freq = Counter(x)
# d = []
# for key, val in freq.items():
#   if val == 1:
#     d.append(key)
# d.sort()
# print(d[-2])

# TC: O(N)


# Q2. First non-repeating element
# Return the first element that occurs exactly once.
# Input:  [4, 5, 1, 2, 1, 4, 5]
# Output: 2

# from collections import Counter
# x = [1,4,2,2,1,3]
# freq = Counter(x)
# for key, value in freq.items():
#   if value == 1:
#     print(key)
#     exit()

# Tc: O(N)


# Q3. Move zeros to the end
# Preserve the relative order of non-zero elements.
# Input:  [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]

# nums = [0, 1, 0, 3, 12]
# l, r = 0, 0
# for num in nums:
#     if num != 0:
#         nums[l], nums[r] = nums[r], nums[l]
#         l += 1
#         r += 1
#     else:
#         r += 1
        
# print(nums)

# or 

# position = 0
# for i in range(len(arr)):
#     if arr[i] != 0:
#         arr[position], arr[i] = arr[i], arr[position]
#         position += 1
# return arr



# Level 2 — Hashing

# Q4. Two Sum
# Return indices of two elements whose sum equals the target.
# Input:
# nums = [3, 2, 4]
# target = 6

# Output: [1, 2]


# nums = list(map(int, input().split()))
# target = int(input())
# seen = {}
# for i in range(len(nums)):
#     if (target - nums[i]) in seen:
#         print([seen[target-nums[i]], i])
#         exit()
#     seen[nums[i]] = i
    


# Q5. Longest consecutive sequence
# Find the length of the longest sequence of consecutive integers. 
# The numbers don't need to be adjacent in the original array.
# Input:  [100, 4, 200, 1, 3, 2]
# Output: 4
# Explanation: [1, 2, 3, 4]
# Target complexity: O(n) average.

# nums = list(map(int, input().split()))
# nums.sort()
# longest = 2
# current = 2
# if len(nums) == 1: 
#     print(1)
#     exit()
# diff = nums[1]-nums[0]
# for i in range(2, len(nums)+1):
#     if nums[i] - nums[i-1] == diff:
#         current += 1
#     else:
#         diff = nums[i] - nums[i-1]
#         current = 2
#     longest = max(longest, current)

# print(longest)



# Level 3 — Prefix sums and subarrays
# Q6. Maximum subarray sum
# Input:  [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# Output: 6

# kadanes algo

# nums = list(map(int, input().split()))
# m = nums[0]
# s = nums[0]
# for i in range(1, len(nums)):
#     s = max(nums[i], s + nums[i])   # start fresh HERE, or extend
#     m = max(m, s)
# print(m)



# Q7. Subarray sum equals K
# Count the number of continuous subarrays whose sum equals k.
# Input:
# nums = [1, 1, 1]
# k = 2

# Output: 2
# Hint: Prefix sum + hashmap.
# Think about this:
# If the current prefix sum is current_sum, what earlier prefix sum would make the difference equal to k?

# Example 2:

# nums = [1, 2, 3, -3, 1], k = 3

# Output: 4

# Subarrays: [1,2], [3], [1,2,3,-3], [2,3,-3,1]

nums = list(map(int, input().split()))
k = int(input())





