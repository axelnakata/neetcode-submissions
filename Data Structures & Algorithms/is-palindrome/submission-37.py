class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = 0
        b = 0

        s = s.lower()

        for i in range(int(len(s)/2) + 1):
            print(s[a], a , len(s)-1-b, s[len(s)-1-b])
            if s[a].isalnum() and s[len(s)-1-b].isalnum():
                # print(s[a], s[len(s)-1-b])

                if s[a] != s[len(s)-1-b]:
                    return False

                a += 1
                b += 1
            elif s[a].isalnum():
                b += 1
            else:
                a += 1
            
        return True
