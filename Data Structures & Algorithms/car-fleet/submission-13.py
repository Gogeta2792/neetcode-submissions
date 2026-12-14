class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted([(p, s) for p, s in zip(position, speed)], reverse = True)
        fleets = 0
        slowest = 0

        for p, s in cars:
            time = (target - p) / s
            if not fleets or time > slowest:
                slowest = time
                fleets += 1
        
        return fleets