class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hash_map={}
        # for i in range (0, len(nums)):
        #     if nums[i] in hash_map:
        #         hash_map[nums[i]] +=1
        #     else:
        #         hash_map[nums[i]] =1
        
        # result=[]
        # while len(result) < k:
        #     selected_keys=[]
        #     max_freq = max (hash_map.values())
        #     for key,value in hash_map.items():
        #         if value == max_freq and len(result) < k:
        #             result.append(key)
        #             selected_keys.append(key)
        #     for key in selected_keys:
        #         hash_map.pop(key)
        # return result  
        hash_map ={}
        for i in range (0, len(nums)):
            if nums[i] in hash_map:
                hash_map[nums[i]] +=1
            else:
                hash_map[nums[i]] =1
        bucket = [[] for _ in range (len(nums) + 1 )]
        for key, value in hash_map.items():
            bucket[value].append(key)
        result = []
        for i in range (len(nums) , 0 ,-1):
            for num in bucket[i]:
                if len(result) < k:
                    result.append(num)
        return result
        

