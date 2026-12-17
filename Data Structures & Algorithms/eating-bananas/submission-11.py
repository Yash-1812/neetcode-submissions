class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def get_hours(rate):
            s = 0
            for p in piles:
                if p % rate == 0:
                    s += p // rate
                else:
                    s += (p // rate) + 1
            return s

        left = 1
        right = max(piles)
        while left <= right:
            mid = (left + right) // 2
            hrs = get_hours(mid)
            if hrs <= h:
                right = mid - 1
            else:
                left = mid + 1
        return left