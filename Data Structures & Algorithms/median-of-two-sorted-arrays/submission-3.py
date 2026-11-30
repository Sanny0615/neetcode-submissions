class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        total=len(nums1)+len(nums2)
        half=(total+1)//2
        start=0
        end=len(nums1)
        while start <= end:
            p1 =(start+end)//2
            p2=half-p1

            l1=nums1[p1-1] if p1 > 0 else float("-inf")
            r1=nums1[p1] if p1 < len(nums1) else float("inf")
            l2=nums2[p2-1] if p2 > 0 else float("-inf")
            r2=nums2[p2] if p2 < len(nums2) else float("inf")

            if max(l1,l2) <= min(r1,r2):
                if total % 2 ==0:
                    return (max(l1,l2)+min(r1,r2))/2
                else:
                    return float(max(l1,l2))
            elif l1 > r2:
                end = p1-1
            else :
                start=p1+1


        