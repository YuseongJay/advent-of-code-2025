point = 50
secret = 0

with open('input.txt') as f:
    while input := f.readline():
        command = input[0]
        count = int(input[1:]) % 100

        if command == 'L':
            point -= count
        elif command == 'R':
            point += count

        if point < 0:
            point = 100 + point
        elif point > 99:
            point = point - 100
        
        if point == 0:
            secret += 1

print(secret)
