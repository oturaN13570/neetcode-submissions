class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        count = 0
        counts = []
        for i, x in enumerate(s):
            if x not in seen or seen[x] < i - count:
                count += 1
                seen[x] = i
            else:
                counts.append(count)
                count = i - seen[x]
                seen[x] = i
        counts.append(count)
        return max(counts)  