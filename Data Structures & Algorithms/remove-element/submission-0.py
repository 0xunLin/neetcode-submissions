class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for num in nums:
            if num!=val:
                k += 1
        position = 0
        for i in range(len(nums)):
            if nums[i]!=val:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1
        return k