class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1 = {}
        dic2= {}

        for n in s:
            if n in dic1:
                dic1[n]+=1
            else:
                dic1[n]=1

        for n in t:
            if n in dic2:
                dic2[n]+=1
            else:
                dic2[n]=1 

        return dic1==dic2