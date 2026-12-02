FILE_NAME = "input.txt"
PATTERN = ["r","o","y","g","b","v"]

def get_dist_between_2_points(a, b):
    if a == b:
        return len(PATTERN)
    elif PATTERN.index(a) > PATTERN.index(b):
        return PATTERN.index(b) - PATTERN.index(a) + len(PATTERN)
    else:
        return PATTERN.index(b) - PATTERN.index(a)

# PART 1
def get_travelled_dist_p1(file):
    for line in file:
        line = list(line.strip())

    distance = 0
    index_start = 0
    for i in range(len(line)):
        distance_travelled = get_dist_between_2_points(PATTERN[index_start], line[i])
        distance += distance_travelled
        index_start += distance_travelled
        if index_start >= len(PATTERN):
            index_start -= len(PATTERN)

    return distance

def fulminating_farmland_pt1():
    file = open(FILE_NAME, "r")
    distance = get_travelled_dist_p1(file)
    file.close()
    return distance


# PART 2
def get_next_stop(a, instructions_dict):
    if instructions_dict[a] > 0:
        return a
    else:
        max_dist = 0
        instruction = ""
        for i in instructions_dict.keys():
            if instructions_dict[i] > 0:
                new_dist = get_dist_between_2_points(a, i)
                if new_dist > max_dist:
                    max_dist = new_dist
                    instruction = i
    return instruction

def check_all_instructions_done(instructions_dict):
    for key in instructions_dict.keys():
        if instructions_dict[key] > 0:
            return False
    return True

def get_travelled_dist_p2(file):
    for line in file:
        line = list(line.strip())

    instructions_dict = {}
    for instruction in line:
        if instruction in instructions_dict.keys():
            instructions_dict[instruction] += 1
        else:
            instructions_dict[instruction] = 1

    distance = 0
    index_start = 0
    while not check_all_instructions_done(instructions_dict):
        instruction = get_next_stop(PATTERN[index_start], instructions_dict)
        distance_travelled = get_dist_between_2_points(PATTERN[index_start], instruction)
        distance += distance_travelled
        index_start += distance_travelled
        if index_start >= len(PATTERN):
            index_start -= len(PATTERN)
        instructions_dict[instruction] -= 1

    return distance

def fulminating_farmland_pt2():
    file = open(FILE_NAME, "r")
    distance = get_travelled_dist_p2(file)
    file.close()
    return distance

### TEST AREA
# PART 1
# print(fulminating_farmland_pt1())
# Output: 3544

# PART 2
# print(fulminating_farmland_pt2())
# Output: 5683

