class CountSquares:
    # Track frequency and points
    
    def __init__(self):
        self.pts = []
        self.freq = defaultdict(int)


    def add(self, point: List[int]) -> None:
        # Add points to the list and frequencies
        self.freq[tuple(point)] += 1
        self.pts.append(point)
            

    def count(self, point: List[int]) -> int:
        # Use the coordinates to find if there are rectangles
        ways = 0
        nx, ny = point

        for x, y in self.pts:
            if nx == x or ny == y or abs(nx - x) != abs(ny - y):
                continue
            ways += self.freq[(x, ny)]*self.freq[(nx, y)]

        return ways

