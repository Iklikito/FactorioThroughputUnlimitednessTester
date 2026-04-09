from enum import Enum

class EntityType(Enum):
    belt = 0
    splitter_left = 1
    splitter_right = 2
    underground_belt = 3

    def __str__(self):
        if self == EntityType.belt:
            return "belt"
        elif self == EntityType.splitter_left:
            return "splitter-left"
        elif self == EntityType.splitter_right:
            return "splitter-right"
        elif self == EntityType.underground_belt:
            return "underground-belt"
        else:
            return "?"
        
    def __repr__(self):
        return str(self)
