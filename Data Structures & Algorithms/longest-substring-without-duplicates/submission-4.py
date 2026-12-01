class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = right = 0
        max_len = 0

        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])
                max_len = max(max_len, right - left + 1)
                right += 1                 # expand the window
            else:
                seen.remove(s[left])       # shrink until the duplicate is gone
                left += 1

        return max_len
        