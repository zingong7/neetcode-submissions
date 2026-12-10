class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        strdict1={}
        strdict2={}
        for i in s:
            strdict1[i] = strdict1.get(i,0) + 1


        for j in t:
            strdict2[j] = strdict2.get(j,0) + 1
        return strdict1 == strdict2