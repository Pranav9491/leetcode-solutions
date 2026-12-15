class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        maxi=0
        l=0
        seen=set()
        for r in range(n):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            maxi=max(maxi,r-l+1)
        return maxi



        # n=len(s)
        # maxi=0
        # for i in range(n):
        #     seen=set()
        #     for j in range(i,n):
        #         if s[j] in seen:
        #             break
        #         seen.add(s[j])
        #         maxi=max(maxi,j-i+1)
        # return maxi

        