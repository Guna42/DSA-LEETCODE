class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:

        s = set(nums)
        arr = []

        for i in range(1, len(nums) + 1):
            if i not in s:
                arr.append(i)

        return arr