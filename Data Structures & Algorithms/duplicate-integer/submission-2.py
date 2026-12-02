class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occurs = set()
        for num in nums:
            if num in occurs: 
                return True
            occurs.add(num)
        return False
       
        
        