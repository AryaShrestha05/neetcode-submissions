class Solution:
    def numDecodings(self, s: str) -> int:
        "1212"
        "1"
        cache = {len(s): 1}

        def dp(i):
            if i in cache:
                return cache[i]
            if s[i] == "0":
                return 0
            
            res = dp(i + 1)
            if (i + 1 < len(s) and (
                s[i] == "1" or 
                (s[i] == "2" and s[i+1] in "0123456")
            )):
                res += dp(i + 2)
            cache[i] = res
            return res
        return dp(0) if s else 0            



