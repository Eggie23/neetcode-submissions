class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    
        words = {}

        for string in strs:
            words[''.join(sorted(string))] = []

        for string in strs:
            if ''.join(sorted(string)) in words:
                words[''.join(sorted(string))].append(string)

        return list(words.values())