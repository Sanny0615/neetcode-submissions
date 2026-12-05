class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start=1
        end=max(piles)
        ans=0
        while start<=end:
            mid = (start+end)//2
            h1=0
            for i in piles:
                h1 += (i//mid)
                if i%mid!=0:
                    h1+=1
            if h1<=h:
                ans=mid
                end=mid-1
            else:
                start=mid+1
        return ans

                
