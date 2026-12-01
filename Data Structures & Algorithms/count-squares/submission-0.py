class CountSquares:

    def __init__(self):
        # dictionaries storing points by their x and y coordinates
        self.x = defaultdict(list)
        self.y = defaultdict(list)

    def add(self, point: List[int]) -> None:
        x1, y1 = point[0], point[1]
        self.x[x1].append(point[:])
        self.y[y1].append(point[:])

    def count(self, point: List[int]) -> int:
        # get all points on x = x1 and all points on y = y1
        x1, y1 = point[0], point[1]
        xpoints = self.x[x1]
        ypoints = self.y[y1]
        ans = 0
        for xp, yp in xpoints:
            vertical = int(abs(yp - y1))
            if vertical == 0: continue
            # left 
            left = self.x[x1 - vertical]
            left = [a for a in left if a[1] == y1]
            
            # top/bottom left 
            topLeft = self.x[x1 - vertical]
            topLeft = [a for a in topLeft if a[1] == yp]

            # right 
            right = self.x[x1 + vertical]
            right = [a for a in right if a[1] == y1]

            # top/bottom right 
            topRight = self.x[x1 + vertical]
            topRight = [a for a in topRight if a[1] == yp]

            ans += (len(topLeft) * len(left))
            ans += (len(topRight) * len(right))
        return ans


