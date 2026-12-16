class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        least, most = max(weights), sum(weights)
        while least<most:
            mid = (least+most)//2
            day_count = 1
            current_load = 0
            for weight in weights:
                if current_load+weight<=mid:
                    current_load += weight
                else:
                    day_count += 1
                    current_load = weight
            if day_count<=days:
                most = mid
            else:
                least = mid+1
        return least