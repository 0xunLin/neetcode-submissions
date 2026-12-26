class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.divide(nums)

    def merge(self, left, right):
        result = []
        i, j = 0, 0
        while i<len(left) and j<len(right):
            if left[i]<=right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result
        
    def divide(self, arr):
        if len(arr)<=1:
            return arr
        mid = len(arr)//2
        left = arr[:mid]
        right = arr[mid:]
        left = self.divide(left)
        right = self.divide(right)
        return self.merge(left, right)