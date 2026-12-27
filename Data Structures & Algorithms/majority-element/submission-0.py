class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # hash_map={}
        # for i in range(0,len(nums)):
        #     if nums[i] not in hash_map:
        #         hash_map[nums[i]]=1
        #     else:hash_map[nums[i]]+=1
        # for i,j in hash_map.items():
        #   if j> len(nums)//2:
        #      return i
        majority= None
        count=0
        for num in nums:
            if count == 0:
                majority = num
            if num == majority: count+=1
            else :count-=1
        return majority