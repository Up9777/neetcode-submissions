class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) > 0 :
          nums = nums + nums

        return nums        