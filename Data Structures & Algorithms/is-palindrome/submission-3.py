class Solution:
    def isPalindrome(self, s: str) -> bool:
        rt=0#its supposed to be left but I mixed them up
        lft=len(s)-1
        s=s.lower()

        while rt<lft:
            while not s[rt].isalnum():
                rt+=1
                if rt==len(s):
                    break
            while not s[lft].isalnum():
                lft-=1
                if lft==-1:
                    break
            if lft>-1 and rt<len(s):
             if s[lft]!=s[rt]:
                return False
            rt+=1
            lft-=1
        return True
        