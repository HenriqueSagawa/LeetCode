class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        maior = ""

        for i in range(len(s)):
            for j in range(i+1, len(s) + 1):
                sub = s[i:j]
                if sub == sub[::-1] and len(sub) > len(maior):
                    maior = sub

        return maior
        

test = Solution()

print(test.longestPalindrome("bb"))