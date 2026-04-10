import base64
import zlib
import json
from math import floor
import networkx as nx
from EntityType import EntityType
from Direction import Direction
from collections import deque

class BlueprintStringDecoder:
    def entity_list(self, blueprint_string):
        decoded = base64.b64decode(blueprint_string[1:])
        decompressed = zlib.decompress(decoded)
        blueprint_json = json.loads(decompressed)
        blueprint_entities = blueprint_json["blueprint"]["entities"]
        return blueprint_entities

    def coordinate_bounds(self, entity_list):
        min_x, max_x, min_y, max_y = float('inf'), float('-inf'), float('inf'), float('-inf')
        
        for entity in entity_list:
            x, y = entity["position"]["x"], entity["position"]["y"]
            min_x = min(min_x, x)
            max_x = max(max_x, x)
            min_y = min(min_y, y)
            max_y = max(max_y, y)

        return min_x, max_x, min_y, max_y

    def place_entity_on_grid(self, grid, relative_x, relative_y, name, direction):
        if name == "express-transport-belt":
            row_index = floor(relative_y)
            col_index = floor(relative_x)
            grid[row_index][col_index] = (EntityType.belt, direction)

        elif name == "express-splitter":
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

            elif direction == Direction.LEFT:
                row_index_left_cell  = floor(relative_y + 0.5)
                row_index_right_cell = floor(relative_y - 0.5)
                col_index_left_cell  = floor(relative_x)
                col_index_right_cell = floor(relative_x)

            elif direction == Direction.DOWN:
                row_index_left_cell  = floor(relative_y)
                row_index_right_cell = floor(relative_y)
                col_index_left_cell  = floor(relative_x + 0.5)
                col_index_right_cell = floor(relative_x - 0.5)

            else:
                raise ValueError("Could not place the splitter at " + str(relative_x) + ", " + str(relative_y) + " due to unrecognizable direction.")

            grid[row_index_left_cell ][col_index_left_cell ] = (EntityType.splitter_left , direction)
            grid[row_index_right_cell][col_index_right_cell] = (EntityType.splitter_right, direction)
            
            #if direction.is_vertical():
            #    row_index_left_cell  = floor(relative_y)
            #    row_index_right_cell = floor(relative_y)
            #    col_index_left_cell  = floor(relative_x - 0.5)
            #    col_index_right_cell = floor(relative_x + 0.5)

            #    grid[row_index_left_cell ][col_index_left_cell ] = (EntityType.splitter_left , direction)
            #    grid[row_index_right_cell][col_index_right_cell] = (EntityType.splitter_right, direction)

            #elif direction.is_horizontal():
            #    row_index_left_cell  = floor(relative_y - 0.5)
            #    row_index_right_cell = floor(relative_y + 0.5)
            #    col_index_left_cell  = floor(relative_x)
            #    col_index_right_cell = floor(relative_x)

            #    grid[row_index_left_cell ][col_index_left_cell ] = (EntityType.splitter_left , direction)
            #    grid[row_index_right_cell][col_index_right_cell] = (EntityType.splitter_right, direction)

            #else:
            #    raise ValueError("Something went wrong. Could not place the splitter.")

        elif name == "express-underground-belt":
            row_index = floor(relative_y)
            col_index = floor(relative_x)
            grid[row_index][col_index] = (EntityType.underground_belt, direction)

        else:
            raise ValueError("Cannot recognize the entity.")

    def blueprint_grid(self, blueprint_string):
        blueprint_entities = self.entity_list(blueprint_string)

        min_x, max_x, min_y, max_y = self.coordinate_bounds(blueprint_entities)
        blueprint_grid = [[None for _ in range(int(max_x - min_x) + 1)] for _ in range(int(max_y - min_y) + 1)]
        
        for entity in blueprint_entities:
            x, y = entity["position"]["x"], entity["position"]["y"]
            relative_x, relative_y = x - min_x, y - min_y
            name = entity["name"]
            direction = Direction(entity.get("direction", 0)//2)
            self.place_entity_on_grid(blueprint_grid, relative_x, relative_y, name, direction)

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

    def is_in_bounds(self, row_index, column_index, grid):
        return row_index < 0 or row_index >= len(grid) or column_index < 0 or column_index >= len(grid[0])

    def move_along(self, row_index, column_index, grid):
        if self.is_in_bounds(row_index, column_index, grid):
            raise ValueError("Moved out of bounds during tracing.")
        
        cell = grid[row_index][column_index]
        if cell is None:
            raise ValueError("One of the paths leads to the ground")

        entity_type, direction = cell
        direction_vector = direction.vector()

        while entity_type not in [EntityType.splitter_left, EntityType.splitter_right] and row_index != 0:
            if entity_type == EntityType.belt:
                row_index    += direction_vector[0]
                column_index += direction_vector[1]

            elif entity_type == EntityType.underground_belt:
                next_row_index    = row_index    + direction_vector[0]
                next_column_index = column_index + direction_vector[1]
                next_entity_type, next_direction = grid[next_row_index][next_column_index]
                while (next_entity_type != EntityType.underground_belt or next_direction != direction):
                    next_row_index    += direction_vector[0]
                    next_column_index += direction_vector[1]
                    next_entity_type, next_direction = grid[next_row_index][next_column_index]
               
                row_index    = next_row_index    + direction_vector[0]
                column_index = next_column_index + direction_vector[1]

            else:
                raise ValueError("...")
            
            entity_type, direction = grid[row_index][column_index]
            direction_vector = direction.vector()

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
                next_row_index, next_column_index = self.move_along(row_index+direction_vector[0], column_index+direction_vector[1], grid)
                next_node_label = coord_to_node[(next_row_index, next_column_index)]
                network.add_edge("s", node_label, capacity=1)
                network.add_edge(node_label, next_node_label, capacity=1)

            else:
                raise ValueError("...")

        elif entity_type == EntityType.splitter_left:
            next_row_index_left , next_column_index_left  = self.move_along(row_index+direction_vector[0]                    , column_index+direction_vector[1]                    , grid)
            next_row_index_right, next_column_index_right = self.move_along(row_index+direction_vector[0]+direction_vector[1], column_index+direction_vector[1]-direction_vector[0], grid)

            next_node_label_left  = coord_to_node[(next_row_index_left , next_column_index_left)]
            next_node_label_right = coord_to_node[(next_row_index_right, next_column_index_right)]

            network.add_edge(node_label, next_node_label_left, capacity=1)
            if next_node_label_right != next_node_label_left:
                network.add_edge(node_label, next_node_label_right, capacity=1)

        else:
            raise ValueError("...")

    def balancer_network(self, blueprint_string):
        balancer_grid = self.blueprint_grid(blueprint_string)
        coordinate_to_node = self.coordinate_to_node(balancer_grid)
        balancer_network = nx.DiGraph()

        print("Coordinate to node dictionary:")
        print(coordinate_to_node)
        print()
        
        print("Balancer grid:")
        for row in balancer_grid:
            print(row)
        print()

        for row_index, column_index in coordinate_to_node:
            self.connect_to_next_nodes(row_index, column_index, balancer_grid, coordinate_to_node, balancer_network)

        return balancer_network

blueprint_string_decoder = BlueprintStringDecoder()

# 2x6 non-TU
example_blueprint_string = "0eJylltuOwiAQht9lrqkp9KDLq2yMaZVsSJA2gEZj+u6b2tQ1Fkqne9kD/z8zzMfwgFpdRGukdsAfII+NtsC/H2Dlj65U/87dWwEcrtK4S6WAgK7O/Yvhj4RBR0Dqk7gBpx1BrCzfVrJuT0BoJ50UQwDPh/tBX861MMDpa7W4tUZYmzhTads2xiW1UA4ItI2VTja6t74BT7JNQeAOPKGboiNwkkYch++sj/PDgOEN6GjANkXnkczwkiwimf9Dkvoli4mkbZV0ThhfyrNSJT66NJLwFi0ZU9wh8p1P9wsdW6xjaIqWjHUMxZMT6xiKZyXMYukzWEHO6JB+GuQ+gxUcvVJIA1WZgrT8BJlE7S3LlK8ZVMddTBcITymLngGhKkzxWn4GhDTxoMUk2RS02CkQUsLzFd5172Ca0hYONbDpXl08ZDEEGB4rFLZsBWKjwbJLwIoJRt8MfJL4CfZCd1nMeOJGOgIjg+F5SyKSGYa3dK6e2fp5tmj2ZPjhFumAbD1onoj3BKQTZ+BvN3cCqqqFAg7sUB7qSlX6+CzsVRg7NM6O5tsvti1ymhVp8XfxLrpf35D9nA=="

print("\nInput string:", example_blueprint_string, "\n")

balancer_network = blueprint_string_decoder.balancer_network(example_blueprint_string)

print("=============================\n")
print("Balancer network:")
print(balancer_network.edges())