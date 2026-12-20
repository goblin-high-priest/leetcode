class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        mapping = {}
        s = s.split(" ")
        visited = set()

        if len(pattern) != len(s):
            return False

        for i in range(len(pattern)):
            c = pattern[i]

            if c not in mapping:

                if s[i] in visited:
                    return False

                mapping[c] = s[i]
                visited.add(s[i])
                
            elif mapping[c] != s[i]:
                return False
        
        return True
              
