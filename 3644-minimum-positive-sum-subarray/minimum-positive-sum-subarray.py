class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        
        i = 0
        min_sum = float("inf")
        l1 = min_sum


        while i<len(nums):

            j=i
            sum1 = 0
            while j-i+1<=r and j<len(nums):

                sum1 = sum1 + nums[j]

                length = j-i+1

                if length>=l and sum1>0:
                    min_sum = min(min_sum,sum1)

                j+=1

            i+=1


        if min_sum == l1:
            return -1

        return min_sum
