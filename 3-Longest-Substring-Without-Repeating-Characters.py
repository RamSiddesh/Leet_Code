class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        max_len = 0
        hashmap = {}
        window = []

        for i in range(len(s)):

            if s[i] not in hashmap:
                hashmap[s[i]] = 1

            if hashmap[s[i]] <= 1 and s[i] not in window:
                hashmap[s[i]] += 1
                window.append(s[i])
                max_len = max(max_len,len(window))
            else:
                hashmap[s[i]] += 1
                window.append(s[i])
                while window[0] != s[i]:
                    hashmap[window[0]] -= 1
                    del window[0]
                hashmap[window[0]] -= 1
                del window[0]
            
            max_len = max(max_len,len(window))
        return max_len




            
            
