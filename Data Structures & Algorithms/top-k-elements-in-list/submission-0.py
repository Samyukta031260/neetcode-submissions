class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        result=[]
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        n=sorted(freq.values(),reverse=True)
        for i in n[:k]:
            for key in freq:
                if freq[key]==i and key not in result:
                    result.append(key)
        return result
        