point = 50
secret = 0

with open('input.txt') as f:
    while row := f.readline():
        command = row[0]
        count = int(row[1:])

        secret += count // 100
        count %= 100

        if count != 0:
            if command == 'L':
                if point - count < 0 and point != 0:
                    secret += 1
                point -= count
                if point < 0:
                    point += 100
                if point == 0:
                    secret += 1
            elif command == 'R':
                point += count
                if point > 99:
                    point -= 100
                    secret += 1
                # if point == 0:
                #     secret += 1

            # if point < 0:
            #     point = 100 + point
            #     secret += 1
            # elif point > 99:
            #     point = point - 100
            #     secret += 1
        
        # input(f'현재 상태 {command}, {count}, {point}, {secret}')

print(secret)
