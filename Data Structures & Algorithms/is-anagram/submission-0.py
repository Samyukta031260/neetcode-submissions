class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq1={}
        freq2={}
        if len(s)!=len(t):
            return False
        else:
            for i in s:
                if i in freq1:
                    freq1[i]+=1
                else:
                    freq1[i]=1
            for j in t:
                if j in freq2:
                    freq2[j]+=1
                else:
                    freq2[j]=1

            if freq1==freq2:
                return True
        return False
