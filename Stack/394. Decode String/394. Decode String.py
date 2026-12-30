class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current = ""
        number = 0
        for ch in s:
            if ch.isdigit():
                number = number * 10 + int(ch)
            elif ch == "[":
                stack.append((current, number))
                current = ""
                number = 0
            elif ch == "]":
                previous, repeat = stack.pop()
                current = previous + current * repeat
            else:
                current += ch
        return current

solution = Solution()
print(solution.decodeString("3[a]2[bc]"))      # Output: aaabcbc
print(solution.decodeString("3[a2[c]]"))       # Output: accaccacc
print(solution.decodeString("2[abc]3[cd]ef"))  # Output: abcabccdcdcdef
