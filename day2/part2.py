from pathlib import Path
import math


def filter_invalid_product_ids(first, last):
    return [id for id in range(first, last + 1) if is_invalid_product_id2(id)[0]]


def is_invalid_product_id2(id: int):
    s = str(id)
    length = len(s)

    # 패턴의 길이는 1부터 전체 길이의 절반(length // 2)까지만 가능
    for i in range(1, length // 2 + 1):
        
        # 1. 전체 길이가 패턴 길이(i)로 나누어 떨어져야 함
        if length % i == 0:
            pattern = s[:i]          # 가정된 패턴
            repeat_count = length // i # 반복 횟수
            
            # 2. 패턴을 반복했을 때 원본과 같은지 확인
            if pattern * repeat_count == s:
                return True, pattern  # 반복됨 (패턴 반환)
                
    return False, None  # 반복되는 패턴 없음


script_dir = Path(__file__).resolve().parent

with open(f'{script_dir}/input.txt') as f:
    ranges = f.read().split(',')
    ids = []
    for [first, last] in [product_id_range.split('-') for product_id_range in ranges]:
        result = filter_invalid_product_ids(int(first), int(last))
        ids.extend(result)

    print(sum(ids)) 
