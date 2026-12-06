class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        char_lookup = {}
        indeg = {}
        for i in range(26):
            char_lookup[chr(ord('a') + i)] = []
        for word in words:
            for c in word:
                indeg[c] = 0
        for i in range(len(words)-1):
            lower_word = words[i]
            higher_word = words[i+1]
            diff = False
            for i in range(min(len(lower_word), len(higher_word))):
                if (lower_word[i] != higher_word[i]):
                    adj = char_lookup.get(lower_word[i], [])
                    adj.append(higher_word[i])
                    char_lookup[lower_word[i]] = adj
                    indeg[higher_word[i]] = indeg.get(higher_word[i], 0) + 1
                    indeg[lower_word[i]] = indeg.get(lower_word[i], 0)
                    diff = True
                    break
            if (not diff and len(lower_word) > len(higher_word)):
                return ""
        q = deque([])
        for key, val in indeg.items():
            if (val == 0):
                q.append(key)
        ret = ""
        print(q)
        while (len(q)):
            currChar = q.popleft()
            ret += currChar
            for c in char_lookup[currChar]:
                indeg[c] -= 1
                if (indeg[c] == 0):
                    q.append(c)
        print(indeg)
        for key, val in indeg.items():
            if (val != 0):
                return ""
        return ret

            
            
        
            

        