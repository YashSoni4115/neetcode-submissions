class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(p,s) for p, s in zip(position, speed)]
        pairs.sort(key=lambda x: -x[0])

        stack = []

        for p, s in pairs:
            time = (target - p)/s

            if not stack:
                stack.append(time)
                continue
            
            if time > stack[-1]:
                stack.append(time)
            
        return len(stack)