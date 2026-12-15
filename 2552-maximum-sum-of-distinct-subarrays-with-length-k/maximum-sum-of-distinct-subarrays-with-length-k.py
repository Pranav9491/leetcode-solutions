class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        seen=set()
        n=len(nums)
        curr_sum=0
        for i in range(k):
            while nums[i] in seen:
                v=nums[i-len(seen)]
                seen.remove(v)
                curr_sum-=v
            seen.add(nums[i])
            curr_sum+=nums[i]
        ans=curr_sum if len(seen)==k else 0
        for i in range(k,n):
            if len(seen)==k:
                seen.remove(nums[i-k])
                curr_sum-=nums[i-k]
            while nums[i] in seen:
                v=nums[i-len(seen)]
                seen.remove(v)
                curr_sum-=v
            seen.add(nums[i])
            curr_sum+=nums[i]
            if len(seen)==k:
                ans=max(ans,curr_sum)
        return ans



        # seen=set()
        # summ=0
        # for i in range(k):
        #     if s[j] in seen:
        #         break
        #     seen.add(nums[i])
        #     summ+=nums[i]



        # n=len(nums)
        # ans=0
        # for i in range(n-k+1):
        #     sum=0
        #     seen=set()
        #     valid=True
        #     for j in range(i,i+k):
        #         if nums[j] in seen:
        #             valid=False
        #         seen.add(nums[j])
        #         sum+=nums[j]
        #     if valid:
        #         ans=max(ans,sum)
        # return ans