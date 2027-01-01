class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while right > left:
            while right > left and not self.alphanumeric(s[right]):
                right -= 1
            while right > left and not self.alphanumeric(s[left]):
                left += 1

            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1

        return True

    def alphanumeric(self, c):

        return (ord("A") <= ord(c) <= ord("Z") or 
        ord("a") <= ord(c) <= ord("z") or
        ord("0") <= ord(c) <= ord("9")) 