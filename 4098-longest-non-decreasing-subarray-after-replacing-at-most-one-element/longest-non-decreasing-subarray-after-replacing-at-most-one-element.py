class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
        n = len(nums)

        pre = [1] * n

        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                pre[i] = pre[i-1] + 1

        suf = [1] * n

        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                suf[i] = suf[i+1]+1

        ans = min(n,max(pre)+1)

        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                ans = max(
                    ans,pre[i-1]+1+suf[i+1]
                )

        return min(ans,n)
            