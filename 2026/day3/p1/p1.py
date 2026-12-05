
square_count = 0
with open("../input", "r", encoding="utf-8") as file:
	lines = file.read().splitlines()

def find_all_squares(x,y,lines):
	total_squares = 0
	for i in range(x+1, len(lines[y])):
		if lines[y][i] == "#":
			# Check y
			if y + (i-x) >= len(lines) or lines[y+(i-x)][x] != "#":
				continue
			if lines[y+(i-x)][i] != "#":
				continue
			total_squares += 1
	return total_squares 

for y in range(0,len(lines)):
	for x in range(0, len(lines[y])):
		if lines[y][x] == "#":
			square_count += find_all_squares(x, y, lines)
print(square_count)


