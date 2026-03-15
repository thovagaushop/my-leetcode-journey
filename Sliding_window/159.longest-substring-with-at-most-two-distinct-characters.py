
def longestSubstringWithAtMostTwoDistinctCharacters(s: str) -> int:
    chars = [0] * 128
    n = len(s)
    start, end, counter = 0, 0, 0
    maxLen = 0

    while end < n:
        char = s[end]
        if chars[ord(char)] == 0:
            counter += 1
        chars[ord(char)] += 1

        while counter > 2 and start <= end:
            char2 = s[start]
            chars[ord(char2)] -= 1
            if chars[ord(char2)] == 0:
                counter -= 1
            start += 1
        maxLen = max(maxLen, end - start + 1)
        end += 1
    return maxLen

def main():
    s = "ccaabbb"
    print(longestSubstringWithAtMostTwoDistinctCharacters(s))

if __name__ == "__main__":
    main()