class Solution:
    def isValid(self, s: str) -> bool:
        bracket_mapping = { 
            "(" : ")",
            "[": "]",
            "{": "}"}

        stack = []

        for ch in s:
            if ch in bracket_mapping:
                stack.append(bracket_mapping[ch])
            else:
                if len(stack) == 0 or ch != stack[-1]:
                     return False
                stack.pop()
        
        return len(stack) == 0