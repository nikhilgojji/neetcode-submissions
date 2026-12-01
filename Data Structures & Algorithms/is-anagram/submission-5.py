class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_seen = {}
        t_seen = {}

        for let in s:
            s_seen[let] = s_seen.get(let, 0) + 1
        
        for let in t:
            t_seen[let] = t_seen.get(let, 0) + 1
        
        for let in s:
            if s_seen.get(let, 0) == t_seen.get(let, 0):
                continue
            else:
                return False
        
        return True
        

