class Solution:
    def isPalindrome(self, s: str) -> bool:
        rt=0#its supposed to be left but I mixed them up
        lft=len(s)-1
        while rt<lft:
            while rt < lft and not s[rt].isalnum():
                rt+=1
                if rt==len(s):
                    break
            while rt < lft and not s[lft].isalnum():
                lft-=1
                if lft==-1:
                    break
            if s[lft].lower()!=s[rt].lower():
                return False
            rt+=1
            lft-=1
        return True
        