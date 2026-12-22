class CountSquares:

    def __init__(self):
        self.Count = defaultdict(int)
        self.points = []

    def add(self, point: List[int]) -> None:
        self.Count[tuple(point)] += 1
        self.points.append(point)

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0

        for x, y in self.points:
            if (abs(px - x) != abs(py - y)) or px == x or py == y:
                continue
            else:
                res += self.Count[(px, y)] * self.Count[(x, py)]
        
        return res
