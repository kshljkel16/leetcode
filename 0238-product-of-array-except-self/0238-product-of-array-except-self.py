class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        preffix = [1] * n
        suffix = [1] * n
        ans = [1] * n

        for i in range(1,n):
            preffix[i] = preffix[i-1] * nums[i-1]

        for i in range(n-2,-1,-1):
            suffix[i] = suffix[i+1] * nums[i+1]

        for i in range(n):
            ans[i] = preffix[i] * suffix[i]
        return ans
        