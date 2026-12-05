class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        sl = 0
        count = Counter()
        ans = 0

        for f in range(len(s)):
            count[s[f]] += 1

            if (f - sl + 1) - max(count.values()) > k:
                count[s[sl]] -= 1
                sl += 1
            
            ans = max(ans, (f - sl + 1))
        
        return ans