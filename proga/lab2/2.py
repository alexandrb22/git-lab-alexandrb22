x1_bl, y1_bl = map(int, input().split())
x1_br, y1_br = map(int, input().split())

x2_bl, y2_bl = map(int, input().split())
x2_br, y2_br = map(int, input().split())

min_x = min(x1_bl, x2_bl)
min_y = min(y1_bl, y2_bl)

max_x = max(x1_br, x2_br)
max_y = max(y1_br, y2_br)

print(min_x, min_y)
print(max_x, max_y)