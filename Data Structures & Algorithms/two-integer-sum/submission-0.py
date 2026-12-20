class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map={}
        rem=0
        for i in range (0,len(nums)):
            rem = target -nums[i]
            if rem not in hash_map :
                hash_map[nums[i]]=i
            else: return [hash_map[rem],i]
        
