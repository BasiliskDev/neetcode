class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adj_list = {}
        wordList.append(beginWord)
        for fromWord in wordList:
            adj_list[fromWord] = []
            for toWord in wordList:
                if (fromWord == toWord):
                    continue
                diff = 0
                for a, b in zip(fromWord, toWord):
                    if (a != b):
                        diff += 1
                if (diff == 1):
                    adj_list[fromWord].append(toWord)
        q = deque([])
        q.append((beginWord, 1))
        visited = set()
        while (len(q)):
            currWord, currLen = q.popleft()
            if (currWord in visited):
                continue
            if (currWord == endWord):
                return currLen
            visited.add(currWord)
            for newWord in adj_list[currWord]:
                q.append((newWord, currLen+1))
        return 0
        