# The Emergency Power Grid

# We can use Kadanes algorithm for this
# currentSum=0 and maxSum=-inf, for each iter, do cumm sum, if currentsum<0, reset to 0, assign max of maxsum, currsum to maxsum

# def max_power(x, s):
#     currentSum = 0
#     maximumSum = float("-inf")
    
#     for i in range(0, len(s)):
#         #  cumulative sum
#         currentSum += s[i]
        
#         #  resetting the sum
#         if currentSum < 0: currentSum = 0

#         #  best sum
#         maximumSum = max(maximumSum, currentSum)

#     return maximumSum

# x = int(input())
# s = list(map(int, input().split()))[:x]

# print(max_power(x, s))






# Transaction Anomaly Counter