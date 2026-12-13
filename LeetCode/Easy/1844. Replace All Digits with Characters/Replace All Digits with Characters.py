class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ""
        for i, c in enumerate(s):
            if c.isdigit():
                result += self.shift(s[i - 1], int(c))
            else:
                result += c

        # print(result)
        return result

    
    def shift(self, str, num):
        return chr(ord(str) + num)
        
