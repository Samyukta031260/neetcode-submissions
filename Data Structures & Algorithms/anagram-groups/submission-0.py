class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq={}
        for i in strs:
            letters=list(i)
            letters.sort()
            key="".join(letters)
            if key in freq:
                freq[key].append(i)
            else:
                freq[key]=[i]
        return list(freq.values())

        