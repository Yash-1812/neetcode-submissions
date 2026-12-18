class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visited = set(deadends)
        if target in visited or '0000' in deadends:
            return -1
        queue = deque([('0000' , 0)])
        visited.add('0000')
        while queue:
            curr , moves = queue.popleft()
            if curr == target:
                return moves
            for i in range(4):
                digit = int(curr[i])
                for turn in [-1,1]:
                    new_digit = (digit + turn) % 10
                    new_pattern = curr[:i] + str(new_digit) + curr[i + 1:]
                    if new_pattern not in visited:
                        visited.add(new_pattern)
                        queue.append((new_pattern , moves + 1))
        return -1