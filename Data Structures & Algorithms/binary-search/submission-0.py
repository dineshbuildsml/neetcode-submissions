import bisect
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = bisect.bisect_left(nums,target)
        if n >len(nums)-1 or nums[n] != target :
            return -1
        else : return n
        