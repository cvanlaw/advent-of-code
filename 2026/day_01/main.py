import json

def count_items(data: str):
    id_map = {}
    for item in data.split('\n'):
        if item not in id_map:
            id_map[item] = 1
        else:
            id_map[item] = id_map[item] + 1
    return id_map

def part1(data: str):
    item_counts = count_items(data)
    sorted_dict = list(sorted(item_counts.items(), key=lambda item: item[1], reverse=True))   
    return int(sorted_dict[0][0]) * int(sorted_dict[1][0]) * int(sorted_dict[2][0])


def part2(data: str):
    item_counts = count_items(data)
    sorted_dict = list(sorted(item_counts.items(), key=lambda item: item[1], reverse=False))   
    return int(sorted_dict[0][0]) * int(sorted_dict[1][0]) * int(sorted_dict[2][0])
