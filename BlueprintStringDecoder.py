import base64
import zlib
import json
from math import floor
import networkx as nx
from EntityType import EntityType
from Direction import Direction
from LogisticLevel import LogisticLevel

class BlueprintStringDecoder:
    def entity_list_and_version(self, blueprint_string):
        decoded = base64.b64decode(blueprint_string[1:])
        decompressed = zlib.decompress(decoded)
        blueprint_json = json.loads(decompressed)
        blueprint_entities = blueprint_json["blueprint"]["entities"]
        version = blueprint_json["blueprint"]["version"]
        return blueprint_entities, version

    def coordinate_bounds(self, entity_list):
        min_x, max_x, min_y, max_y = float('inf'), float('-inf'), float('inf'), float('-inf')
        
        for entity in entity_list:
            x, y = entity["position"]["x"], entity["position"]["y"]
            if int(x) == x:
                left_x  = x - 0.5
                right_x = x + 0.5
            else:
                left_x = right_x = x
            if int(y) == y:
                upper_y = y + 0.5
                lower_y = y - 0.5
            else:
                upper_y = lower_y = y

            min_x = min(min_x, left_x)
            max_x = max(max_x, right_x)
            min_y = min(min_y, lower_y)
            max_y = max(max_y, upper_y)

        return min_x, max_x, min_y, max_y

    def place_entity_on_grid(self, grid, relative_x, relative_y, name, direction):
        if name.endswith("transport-belt"):
            row_index = floor(relative_y)
            col_index = floor(relative_x)
            grid[row_index][col_index] = (EntityType.belt, direction)

        elif name.endswith("splitter"):
            if   direction == Direction.UP:
                row_index_left_cell  = floor(relative_y)
                row_index_right_cell = floor(relative_y)
                col_index_left_cell  = floor(relative_x - 0.5)
                col_index_right_cell = floor(relative_x + 0.5)

            elif direction == Direction.RIGHT:
                row_index_left_cell  = floor(relative_y - 0.5)
                row_index_right_cell = floor(relative_y + 0.5)
                col_index_left_cell  = floor(relative_x)
                col_index_right_cell = floor(relative_x)

            elif direction == Direction.DOWN:
                row_index_left_cell  = floor(relative_y)
                row_index_right_cell = floor(relative_y)
                col_index_left_cell  = floor(relative_x + 0.5)
                col_index_right_cell = floor(relative_x - 0.5)

            elif direction == Direction.LEFT:
                row_index_left_cell  = floor(relative_y + 0.5)
                row_index_right_cell = floor(relative_y - 0.5)
                col_index_left_cell  = floor(relative_x)
                col_index_right_cell = floor(relative_x)

            else:
                raise ValueError("Could not place the splitter at " + str(relative_x) + ", " + str(relative_y) + " due to unrecognizable direction.")

            grid[row_index_left_cell ][col_index_left_cell ] = (EntityType.splitter_left , direction)
            grid[row_index_right_cell][col_index_right_cell] = (EntityType.splitter_right, direction)

        elif name.endswith("underground-belt"):
            row_index = floor(relative_y)
            col_index = floor(relative_x)
            grid[row_index][col_index] = (EntityType.underground_belt, direction)

        else:
            raise ValueError("Cannot recognize the entity at " + str(relative_x) + ", " + str(relative_y) + ".")

    def update_logistic_levels_set(self, name, logistic_levels_set):
        if name.startswith("express"):
            logistic_levels_set.add(LogisticLevel.blue)

        elif name.startswith("fast"):
            logistic_levels_set.add(LogisticLevel.red)

        else:
            logistic_levels_set.add(LogisticLevel.yellow)

    def blueprint_grid(self, blueprint_string):
        blueprint_entities, version = self.entity_list_and_version(blueprint_string)

        min_x, max_x, min_y, max_y = self.coordinate_bounds(blueprint_entities)
        blueprint_grid = [[None for _ in range(int(max_x - min_x) + 1)] for _ in range(int(max_y - min_y) + 1)]
        
        version_major = version >> 48
        direction_conversion_factor = 4 if version_major >= 2 else 2

        logistic_levels_set = set()
        
        for entity in blueprint_entities:
            x, y = entity["position"]["x"], entity["position"]["y"]
            relative_x, relative_y = x - min_x, y - min_y
            name = entity["name"]
            direction = Direction(entity.get("direction", 0)//direction_conversion_factor)
            self.place_entity_on_grid(blueprint_grid, relative_x, relative_y, name, direction)
            self.update_logistic_levels_set(name, logistic_levels_set)

        if len(logistic_levels_set) > 1:
            raise ValueError("Make sure all belts, underground belts and splitters are of the same logistic level (yellow, red, or blue)")

        return blueprint_grid

    def map_inputs(self, coordinate_to_node, balancer_grid):
        input_count = 0
        for column_index, cell in enumerate(balancer_grid[-1]):
            if cell != None:
                entity_type, direction = cell
                if entity_type == EntityType.belt and direction == Direction.UP:
                    input_count += 1
                    node_label = "s"+str(input_count)
                    coordinate_to_node[(len(balancer_grid)-1, column_index)] = node_label
                else:
                    raise ValueError("Make sure bottom row contains only belts facing up.")
                
    def map_splitters(self, coordinate_to_node, balancer_grid):
        splitter_count = 0
        for row_index, row in enumerate(balancer_grid):
            for column_index, cell in enumerate(row):
                if cell != None:
                    entity_type, direction = cell
                    if entity_type == EntityType.splitter_left:
                        splitter_count += 1
                        node_label = "v" + str(splitter_count)
                        coordinate_to_node[(row_index, column_index)] = node_label

    def map_outsputs(self, coordinate_to_node, balancer_grid):
        output_count = 0
        for column_index, cell in enumerate(balancer_grid[0]):
            if cell != None:
                entity_type, direction = cell
                if entity_type == EntityType.belt and direction == Direction.UP:
                    output_count += 1
                    node_label = "t"+str(output_count)
                    coordinate_to_node[(0, column_index)] = node_label
                else:
                    raise ValueError("Make sure bottom row contains only belts facing up.")

    def coordinate_to_node(self, balancer_grid):
        coordinate_to_node = {}
        
        self.map_inputs(coordinate_to_node, balancer_grid)
        self.map_splitters(coordinate_to_node, balancer_grid)
        self.map_outsputs(coordinate_to_node, balancer_grid)
            
        return coordinate_to_node

    def is_out_of_bounds(self, row_index, column_index, grid):
        return row_index < 0 or row_index >= len(grid) or column_index < 0 or column_index >= len(grid[0])

    def find_underground_belt_exit(self, row_index, column_index, direction, grid):
        next_row_index    = row_index
        next_column_index = column_index
        direction_vector = direction.vector()

        found_exit = False
        while not found_exit:
            next_row_index    += direction_vector[0]
            next_column_index += direction_vector[1]
            if self.is_out_of_bounds(next_row_index, next_column_index, grid):
                raise ValueError("Moved out of bounds during tracing.")
            
            cell = grid[next_row_index][next_column_index]
            if cell is None: continue
            next_entity_type, next_direction = cell
            
            found_exit = next_entity_type == EntityType.underground_belt and next_direction == direction

        exit_row_index, exit_column_index = next_row_index, next_column_index
        return exit_row_index, exit_column_index

    def make_a_step(self, row_index, column_index, entity_type, direction, previous_direction, grid):
        direction_vector = direction.vector()
        
        if entity_type == EntityType.belt:
            row_index    += direction_vector[0]
            column_index += direction_vector[1]

        elif entity_type == EntityType.underground_belt:
            if previous_direction == direction:
                exit_row_index, exit_column_index = self.find_underground_belt_exit(row_index, column_index, direction, grid)
                row_index    = exit_row_index    + direction_vector[0]
                column_index = exit_column_index + direction_vector[1]
            else:
                raise ValueError("Make sure there is no side loading for underground belts.")

        else:
            raise ValueError("...")
        
        return row_index, column_index

    def move_along(self, row_index, column_index, previous_direction, grid):
        if self.is_out_of_bounds(row_index, column_index, grid):
            raise ValueError("Moved out of bounds during tracing.")

        while True:
            cell = grid[row_index][column_index]
            if cell is None:
                return None
            entity_type, direction = cell
            direction_vector = direction.vector()

            found_splitter = entity_type in [EntityType.splitter_left, EntityType.splitter_right]
            found_output   = row_index == 0
            
            if found_output:
                break
            if found_splitter:
                if direction == previous_direction:
                    break
                return None

            temp = previous_direction
            previous_direction = direction
            row_index, column_index = self.make_a_step(row_index, column_index, entity_type, direction, temp, grid)

        if entity_type == EntityType.splitter_right:
            row_index    -= direction_vector[1]
            column_index += direction_vector[0]
        
        return row_index, column_index

    def connect_to_next_nodes(self, row_index, column_index, grid, coord_to_node, network):
        node_label = coord_to_node[(row_index, column_index)]
        entity_type, direction = grid[row_index][column_index]
        direction_vector = direction.vector()

        if entity_type == EntityType.belt:
            if row_index == 0:
                network.add_edge(node_label, "t", capacity=1)

            elif row_index == len(grid)-1:
                next_position = self.move_along(row_index+direction_vector[0], column_index+direction_vector[1], direction, grid)
                if next_position is not None:
                    next_row_index, next_column_index = next_position
                    next_node_label = coord_to_node[(next_row_index, next_column_index)]
                    network.add_edge("s", node_label, capacity=1)
                    network.add_edge(node_label, next_node_label, capacity=1)

            else:
                raise ValueError("...")

        elif entity_type == EntityType.splitter_left:
            next_position_left  = self.move_along(row_index+direction_vector[0]                    , column_index+direction_vector[1]                    , direction, grid)
            next_position_right = self.move_along(row_index+direction_vector[0]+direction_vector[1], column_index+direction_vector[1]-direction_vector[0], direction, grid)

            if next_position_left is not None:
                next_row_index_left , next_column_index_left  = next_position_left
                next_node_label_left  = coord_to_node[(next_row_index_left , next_column_index_left)]

            if next_position_right is not None:
                next_row_index_right, next_column_index_right = next_position_right
                next_node_label_right = coord_to_node[(next_row_index_right, next_column_index_right)]

            if next_position_left != next_position_right:
                if next_position_left is not None:
                    network.add_edge(node_label, next_node_label_left , capacity=1)
                if next_position_right is not None:
                    network.add_edge(node_label, next_node_label_right, capacity=1)
            elif next_position_left is not None:
                network.add_edge(node_label, next_node_label_left, capacity=2)

        else:
            raise ValueError("...")

    def balancer_network(self, blueprint_string):
        balancer_grid = self.blueprint_grid(blueprint_string)
        coordinate_to_node = self.coordinate_to_node(balancer_grid)
        balancer_network = nx.DiGraph()

        for row_index, column_index in coordinate_to_node:
            self.connect_to_next_nodes(row_index, column_index, balancer_grid, coordinate_to_node, balancer_network)

        return balancer_network