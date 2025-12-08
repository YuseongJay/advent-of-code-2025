from pathlib import Path
import math


def filter_invalid_product_ids(first, last):
    return [id for id in range(first, last + 1) if is_invalid_product_id(id)]


def is_invalid_product_id(id: int):
    digit = int(math.log10(id))
    if digit % 2 == 1:
        picker = 10 ** int((digit+1) / 2)
        if int(id / picker) == id % picker:
            return True
    return False


script_dir = Path(__file__).resolve().parent

with open(f'{script_dir}/input.txt') as f:
    ranges = f.read().split(',')
    ids = []
    for [first, last] in [product_id_range.split('-') for product_id_range in ranges]:
        result = filter_invalid_product_ids(int(first), int(last))
        ids.extend(result)

    print(sum(ids)) 
