class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map={}
        if len(s)!= len(t): return False
        for cha in s:
            hash_map[cha]= hash_map.get(cha,0)+1
        for cha in t:
            if cha not in hash_map or hash_map[cha] ==0:
                return False
            hash_map[cha]-=1
        return True