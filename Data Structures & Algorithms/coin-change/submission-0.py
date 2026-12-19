class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        queue = deque([(0,0)])
        visited = set()
        while queue:
            curr , count = queue.popleft()
            for c in coins:
                nxt = curr + c
                if nxt == amount:
                    return count + 1
                if nxt < amount and nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt,count+1))
        return -1        