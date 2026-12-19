# O(nlogn) time and O(n) space complexity

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        arrival = []
        for p, s in cars:
            time = (target-p)/s
            if not arrival or time>arrival[-1]:
                arrival.append(time)
        return len(arrival)

# O(nlogn) time and O(1) space
# class Solution:
#     def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
#         cars = sorted(zip(position, speed), reverse=True)
#         fleet = 0
#         max_time = 0.0
#         for p, s in cars:
#             time = (target - p)/s
#             if time > max_time:
#                 max_time = time
#                 fleet += 1
#         return fleet