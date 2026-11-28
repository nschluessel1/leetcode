class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if (s == ""):
            return True
        if (t == "" and s != ""):
            return False
        if (len(t) == 1 and s != t):
            return False
        t_index = 0
        s_index = 0
        while (t_index < len(t)):
            if (s_index == len(s) - 1):
                return True
            if (s[s_index] == t[t_index]):
                s_index += 1
                t_index += 1
            while(t_index < len(t) and s[s_index] != t[t_index]):
                t_index += 1
            
        if (s_index == len(s)):
            return True
        return False
        

