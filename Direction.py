from enum import Enum

class Direction(Enum):
    UP    = 0
    RIGHT = 1
    DOWN  = 2
    LEFT  = 3

    def vector(self):
        if self == Direction.UP:
            return [-1, 0]
        if self == Direction.RIGHT:
            return [0,  1]
        if self == Direction.DOWN:
            return [1,  0]
        if self == Direction.LEFT:
            return [0, -1]
        raise ValueError("Something went wrong. Review Direction.vector function.")
        
    def is_horizontal(self):
        return self == Direction.RIGHT or self == Direction.LEFT
    
    def is_vertical(self):
        return self == Direction.UP or self == Direction.DOWN
    
    def __str__(self):
        if self == Direction.UP:
            return "UP"
        if self == Direction.RIGHT:
            return "RIGHT"
        if self == Direction.DOWN:
            return "DOWN"
        if self == Direction.LEFT:
            return "LEFT"
        raise ValueError("Something went wrong. Review Direction.__str__ function")
    
    def __repr__(self):
        return self.__str__()