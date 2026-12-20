class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        morseCodes = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        unique = set()
        for word in words:
            letterCodes = []
            for letter in word:
                index = ord(letter) - ord('a')

                letterCodes.append(morseCodes[index])
            
            transformation = ''.join(letterCodes)
            unique.add(transformation)
        
        return len(unique)
