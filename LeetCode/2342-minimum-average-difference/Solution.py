class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)

        totalSum = sum(nums)
        currSum = 0

        minAvgDiff = float('inf')
        ans = 0

        for i in range(n):
            currSum += nums[i]

            avg1 = currSum // (i + 1)

            avg2 = 0 if (n - i - 1) == 0 else (totalSum - currSum) // (n - i - 1)

            diff = abs(avg1 - avg2)

            if diff < minAvgDiff:
                minAvgDiff = diff
                ans = i

        return ans