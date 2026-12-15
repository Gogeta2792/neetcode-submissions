class CountSquares:

    def __init__(self):
        self.point_hash = defaultdict(int)
        self.point_list = []

    def add(self, point: List[int]) -> None:
        self.point_hash[tuple(point)] += 1
        self.point_list.append(point)

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0

        for x, y in self.point_list:
            if (abs(x - px) != abs(y - py)) or x == px or y == py:
                continue
            else:
                res += self.point_hash[(x,py)] * self.point_hash[(px,y)]

        return res