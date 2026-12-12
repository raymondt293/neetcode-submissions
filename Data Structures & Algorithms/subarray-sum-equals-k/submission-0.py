class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        runningSum = {0 : 1}
        res = curSum = 0

        for num in nums:
            curSum += num
            diff = curSum - k

            if diff in runningSum:
                res += runningSum[diff]
            runningSum[curSum] = 1 + runningSum.get(curSum, 0)
        
        return res


        