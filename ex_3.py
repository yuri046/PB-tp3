class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class QuadTree:
    def __init__(self, x_min, x_max,y_min, y_max, capacity):
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        self.capacity = capacity
        self.points = []
        self.NW = self.NE = self.SW = self.SE =None

    def is_leaf(self):
        return self.NW is None

    def contains(self, point):
        return (
            self.x_min <= point.x <= self.x_max and
            self.y_min <= point.y <= self.y_max
        )
    
    def subdivide(self):
        mid_x = (self.x_min + self.x_max) // 2
        mid_y = (self.y_min + self.y_max) // 2

        self.NW = QuadTree(self.x_min, mid_x, mid_y, self.y_max,self.capacity)
        self.NE = QuadTree(mid_x, self.x_max, mid_y, self.y_max, self.capacity)
        self.SW = QuadTree(self.x_min, mid_x, self.y_min, mid_y, self.capacity)
        self.SE = QuadTree(mid_x, self.x_max, self.y_min, mid_y, self.capacity)

    def insert(self, point):
        if not self.contains(point):
            return False
        
        if len(self.points) < self.capacity and self.is_leaf:
            self.points.append(point)
            return True
        
        if self.is_leaf():
            self.subdivide()

        return (
            self.NW.insert(point) or
            self.NE.insert(point) or
            self.SW.insert(point) or
            self.SE.insert(point)
        )
    
    def show(self, level=0):

        print(
            "  " * level,
            f"Região: ({self.x_min}, {self.x_max}) "
            f"({self.y_min}, {self.y_max})",
            f"Pontos: {len(self.points)}"
        )

        if not self.is_leaf():
            self.NW.show(level + 1)
            self.NE.show(level + 1)
            self.SW.show(level + 1)
            self.SE.show(level + 1)

if __name__=="__main__":
    tree = QuadTree(0, 100, 0, 100, 2)
    tree.insert(Point(2, 4))
    tree.insert(Point(3, 4))
    tree.insert(Point(9, 4))
    tree.insert(Point(1, 4))
    tree.insert(Point(1, 2))
    tree.insert(Point(1, 12))
    tree.show()