class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        arr = []

        for n in nums1:
            if n in nums2:
                arr.append(n)

        return list(set(arr))