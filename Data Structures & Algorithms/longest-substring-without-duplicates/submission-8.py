class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        
        slow, fast = 0, 0
        container = set()
        ans = 1

        while fast < len(s):
            if s[fast] not in container:
                container.add(s[fast])
                fast += 1
                ans = max(ans, fast - slow)
            else:
                container.remove(s[slow])
                slow += 1
        
        return ans