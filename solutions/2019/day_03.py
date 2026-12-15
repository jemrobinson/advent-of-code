#! /usr/bin/env python

def extend_wire(input_wire, command):
    direction = command[0]
    distance = int(command[1:])
    for _ in range(distance):
        x, y = input_wire[-1]
        if direction == "R":
            input_wire.append((x + 1, y))
        elif direction == "L":
            input_wire.append((x - 1, y))
        elif direction == "U":
            input_wire.append((x, y + 1))
        elif direction == "D":
            input_wire.append((x, y - 1))
        else:
            raise ValueError("Did not recognise direction '{}'".format(direction))
    return input_wire

def traverse_path(input_wire, path):
    commands = path.split(",")
    for command in path.split(","):
        input_wire = extend_wire(input_wire, command)
    return input_wire


def get_intersections(wire1, wire2):
    return list(set(wire1[1:]) & set(wire2[1:]))

def manhattan(point):
    return abs(point[0]) + abs(point[1])

def get_closest(points):
    return min(points, key=lambda p: manhattan(p))

def get_shortest(points, wire1, wire2):
    return min([wire1.index(p) + wire2.index(p) for p in points])

def path_to_closest_intersection(path1, path2):
    wire1 = traverse_path([(0, 0)], path1)
    wire2 = traverse_path([(0, 0)], path2)
    intersections = get_intersections(wire1, wire2)
    point = get_closest(intersections)
    return manhattan(point)

def path_to_shortest_intersection(path1, path2):
    wire1 = traverse_path([(0, 0)], path1)
    wire2 = traverse_path([(0, 0)], path2)
    intersections = get_intersections(wire1, wire2)
    return get_shortest(intersections, wire1, wire2)



# Check that sample inputs work
assert(path_to_closest_intersection("R8,U5,L5,D3", "U7,R6,D4,L4") == 6)
assert(path_to_closest_intersection("R75,D30,R83,U83,L12,D49,R71,U7,L72", "U62,R66,U55,R34,D71,R55,D58,R83") == 159)
assert(path_to_closest_intersection("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51", "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7") == 135)


# Load problem set
with open("data/2019/day-3.txt", "r") as f_input:
    wires = f_input.readlines()
wire1 = wires[0].strip()
wire2 = wires[1].strip()
print("Part01: {}".format(path_to_closest_intersection(wire1, wire2)))

# Check that sample inputs work
assert(path_to_shortest_intersection("R8,U5,L5,D3", "U7,R6,D4,L4") == 30)
assert(path_to_shortest_intersection("R75,D30,R83,U83,L12,D49,R71,U7,L72", "U62,R66,U55,R34,D71,R55,D58,R83") == 610)
assert(path_to_shortest_intersection("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51", "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7") == 410)
print("Part02: {}".format(path_to_shortest_intersection(wire1, wire2)))


