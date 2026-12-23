class Solution:
    def reverseWords(self, s: str) -> str:
        word = s.split()
        revers = word[::-1]
        result = " ".join(revers)
        return result 
sol = Solution()
print(sol.reverseWords("the sky is blue")) 
