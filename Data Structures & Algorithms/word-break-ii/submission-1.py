class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        
            words = set(wordDict)
            memo = {}

            def dfs(i):
                if i == len(s):
                    return [""]
                if i in memo:
                    return memo[i]
                

                sentences = []

                for end in range(i + 1, len(s) + 1):
                    word = s[i:end]
                    if word in words:
                        for suffix in dfs(end):
                            sentence = word + (" " + suffix if suffix else "")
                            sentences.append(sentence)
                
                memo[i] = sentences
                return sentences
            
            return dfs(0)