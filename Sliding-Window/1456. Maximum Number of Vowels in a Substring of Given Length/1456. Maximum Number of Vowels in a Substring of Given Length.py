class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        count = 0
        for i in range(k):
            if s[i] in vowels:
                count += 1
        max_count = count
        for i in range(k, len(s)):
            if s[i] in vowels:
                count += 1
            if s[i - k] in vowels:
                count -= 1
            max_count = max(max_count, count)
        return max_count

solution = Solution()
print(solution.maxVowels("abciiidef", 3))  # Output: 3
print(solution.maxVowels("aeiou", 2))      # Output: 2
print(solution.maxVowels("leetcode", 3))   # Output: 2
