#O(n) time and O(n) space complexity
# class Solution:
#     def majorityElement(self, nums: List[int]) -> int:
#         seen = {}
#         for num in nums:
#             seen[num] = seen.get(num, 0)+1
#         for num in seen:
#             if seen[num]>len(nums)/2:
#                 return num

#O(n) time and O(1) space complexity using BOyer-Moore voting
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = 0
        count = 0
        for num in nums:
            if count==0:
                candidate = num
            if num == candidate:
                count += 1 
            else:
                count -= 1
        return candidate