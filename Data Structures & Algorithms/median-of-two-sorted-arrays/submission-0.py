class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        newList = nums1 + nums2
        newList.sort()

        l = len(newList)

        if (l%2 == 0):
            return (newList[int(l/2)] + newList[int(l/2) - 1])/2.0
        else:
            return newList[int((l-1)/2)]