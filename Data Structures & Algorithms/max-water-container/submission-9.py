class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA = 0
        l,r = 0 , len(heights) -1 

        while l < r:
            width = r - l 
            area = width * min(heights[r],heights[l])
            maxA = max(area,maxA)
            if heights[l] < heights[r]:
                l += 1
            else : 
                r -= 1
            
        
        return maxA 


"""     0 1 2 3 4 5 6 7
height=[1,7,2,5,4,7,3,6]

round 1 : 
l = 1
r = 7
width  = 7 - 6 = 6
area = 6 * min(1,6) = 7 * 1 = 6






"""