class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        vistos = {}


        for i, num in enumerate(nums):
            if (target - num) in vistos:
                return [vistos[target - num], i]
            else:
                vistos[num] = i 
        