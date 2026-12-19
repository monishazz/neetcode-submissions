class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        if len(s) == 0:
            return False
        queue = deque([0])
        visited = set()
        while queue:
            i = queue.popleft()
            if i == len(s):
                return True
            for w in wordDict:
                nxt = i + len(w)
                if nxt not in visited and s.startswith(w, i):
                    visited.add(nxt)
                    queue.append(nxt)
        return False
        