class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        for i in range(min(len(str1), len(str2)), 0, -1):
            if len(str1) % i == 0 and len(str2) % i == 0:
                prefix = str1[:i]
                if prefix * (len(str1) // i) == str1 and prefix * (len(str2) // i) == str2:
                    return prefix
        return ""

solution = Solution()
print(solution.gcdOfStrings("ABCABC", "ABC"))  # Output: "ABC"