class Solution:
    def isPalindrome(self, s: str) -> bool:

        reverse = "".join(list(filter(lambda x: x.isalnum(), s[::-1]))).lower()
        filtered = "".join(list(filter(lambda x: x.isalnum(), s))).lower()

        print(reverse)
        print(filtered)

        return reverse == filtered
        