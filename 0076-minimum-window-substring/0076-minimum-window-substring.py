class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dct1,dct2={},{}
        for i in t:
            dct1[i]=dct1.get(i,0)+1
        have,need=0,len(dct1)
        reslen,indexes=float("infinity"),[-1,-1]
        l=0
        for r in range(len(s)):
            dct2[s[r]]=dct2.get(s[r],0)+1
            if s[r] in dct1 and dct1[s[r]]==dct2[s[r]]:
                have+=1
                while have==need:
                    if reslen>(r-l+1):
                        indexes=[l,r]
                        reslen=r-l+1
                    dct2[s[l]]-=1
                    if s[l] in dct1 and dct2[s[l]]<dct1[s[l]]:
                        have-=1
                    l+=1
        l,r=indexes
        return s[l:r+1]

                    



        