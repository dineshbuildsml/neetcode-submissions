class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right= max (piles)
        while left < right :
            mid = (left + right) //2
            total = 0
            for i in range(0,len(piles)) :
                total += (piles[i] + mid - 1) // mid
            if total > h:
                left = mid + 1
            else:
                right = mid
        return left    