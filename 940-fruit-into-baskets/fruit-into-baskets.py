class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        maxi=0
        l=0
        n=len(fruits)
        freq={}
        for r in range(n):
            freq[fruits[r]]=freq.get(fruits[r],0)+1
            while len(freq)>2:
                freq[fruits[l]]-=1
                if freq[fruits[l]]==0:
                    del freq[fruits[l]]
                l+=1
            maxi=max(maxi,r-l+1)
        return maxi
        


        # maxi=0
        # l=0
        # seen=set()
        # n=len(fruits)
        # for r in range(n):
        #     while len(seen)>2:
        #         seen.remove(fruits[l])
        #         l+=1
        #     seen.add(fruits[r])
        #     maxi=max(maxi,r-l+1)
        # return maxi

        