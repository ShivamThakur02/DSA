class Solution:
    def myAtoi(self, s: str) -> int:
       s=s.strip()
       if not s:
        return 0
       i=0
       n=len(s)
       sign=1
       res=0
       if s[i]=="+":
        i+=1
       elif s[i]=="-":
        sign=-1
        i+=1
       while i<n:
        if not s[i].isdigit():
            break
        else: res=res*10 +int(s[i])
        i+=1
       res=res*sign
       if res< -2**31:
           return -2**31
       elif res>2**31 -1:
           return 2**31 - 1
       return res
