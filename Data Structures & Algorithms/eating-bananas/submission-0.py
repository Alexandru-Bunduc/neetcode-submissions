class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #deci daca h=len(piles), asta inseamna ca raspunsul maxim este max(piles)
        left=1
        right=max(piles)
        while left<=right:
            mid=(left+right)//2
            hours=0
            for i in piles:
                hours+=int(-(-i//mid))
            if hours<=h:
                right=mid-1
            else: left=mid+1
        return left

