FILE_NAME = "input.txt"


def get_product(nb_dict):
    val = 1
    count = 1
    for key in nb_dict.keys():
        val = val * int(key)
        count += 1
        if count > 3:
            break
    return val

# PART 1
def get_3_most_common_ids_product(file):
    nb_dict = {}
    for line in file:
        nb = line.strip()
        if nb in nb_dict.keys():
            nb_dict[nb] += 1
        else:
            nb_dict[nb] = 1

    nb_dict = {k: v for k, v in sorted(nb_dict.items(), key=lambda item: item[1], reverse=True)}
    return get_product(nb_dict)


def dusty_shed_pt1():
    file = open(FILE_NAME, "r")
    val = get_3_most_common_ids_product(file)
    file.close()
    return val


# PART 2
def get_3_least_common_ids_product(file):
    nb_dict = {}
    for line in file:
        nb = line.strip()
        if nb in nb_dict.keys():
            nb_dict[nb] += 1
        else:
            nb_dict[nb] = 1

    nb_dict = {k: v for k, v in sorted(nb_dict.items(), key=lambda item: item[1])}
    return get_product(nb_dict)


def dusty_shed_pt2():
    file = open(FILE_NAME, "r")
    val = get_3_least_common_ids_product(file)
    file.close()
    return val

### TEST AREA
# PART 1
# print(dusty_shed_pt1())
# Output: 76923790

# PART 2
# print(dusty_shed_pt2())
# Output: 117046800
