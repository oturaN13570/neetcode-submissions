class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS = {}
        dictT = {}

        if len(s) != len(t):
            return False
        
        for i in s:
            if i in dictS:
                dictS[i] += 1
            else:
                dictS[i] = 1
        
        for j in t:
            if j in dictT:
                dictT[j] += 1
            else:
                dictT[j] = 1
        
        if dictS == dictT:
            return True
        else:
            return False
