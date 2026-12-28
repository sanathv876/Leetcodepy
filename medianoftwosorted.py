"""
Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

The overall run time complexity should be O(log (m+n)).
"""



class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = self.merge(nums1, nums2)
        length = len(m)
        if length % 2 == 1:
            return float(m[length // 2])
        else:
            middle = length // 2
            return float(m[middle] + m[middle - 1]) / 2.0



    def merge(self, arr1,arr2):
        merged = []
        i = 0
        j = 0
        while len(arr1) > 0 or len(arr2) > 0:
            if len(arr1) == 0:
                merged.append(arr2[j])
                arr2.remove(arr2[j])
            elif len(arr2) == 0:
                merged.append(arr1[i])
                arr1.remove(arr1[i])
            elif arr1[i] < arr2[j]:
                merged.append(arr1[i])
                arr1.remove(arr1[i])
            else:
                merged.append(arr2[j])
                arr2.remove(arr2[j])
        return merged



num1 = [1,3]
num2 = [2,4]

print(Solution().findMedianSortedArrays(num1, num2))