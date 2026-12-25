class CountSquares:

    def __init__(self):
        self.pts = []
        self.freq = defaultdict(int) # If we try to retrive a key that is not inserted, the default will be 0
        

    def add(self, point: List[int]) -> None:
        self.pts.append(point)
        self.freq[tuple(point)] += 1
        

    def count(self, point: List[int]) -> int:
        comb = 0
        px, py = point

        for x, y in self.pts:
            if px == x or py == y or (abs(px - x) != abs(py - y)):
                continue
            comb += self.freq[(x,py)] * self.freq[(px,y)]

        return comb
            
