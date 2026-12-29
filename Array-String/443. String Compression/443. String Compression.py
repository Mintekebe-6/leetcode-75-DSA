class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        i = 0
        while i < len(chars):
            char = chars[i]
            count = 0
            while i < len(chars) and chars[i] == char:
                i += 1
                count += 1
            chars[write] = char
            write += 1
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
        return write

solution = Solution()
chars = ["a","a","b","b","c","c","c"]
length = solution.compress(chars)
print(length, chars[:length])  # Output: 6 ['a', '2', 'b', '2', 'c', '3']
chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
length = solution.compress(chars)
print(length, chars[:length])  # Output: 4 ['a', 'b', '1', '2']
