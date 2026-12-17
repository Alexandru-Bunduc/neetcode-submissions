class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxi=0
        left=0
        right=len(heights)-1
        while left<right:
            p=(right-left)*min(heights[left],heights[right])
            if p>maxi:
                maxi=p
            if heights[left]==min(heights[left],heights[right]):
                left+=1
            else:
                right-=1
        return maxi

