class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        c=0
        m = float('-inf')
        for i in range(len(nums)):
            c=c+nums[i]
            if (m<c):
                m=c
            if c < 0:
                c=0
        return m

        