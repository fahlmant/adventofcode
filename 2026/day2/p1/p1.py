

colors = "roygbv"
current_index = 0
step_count = 0
with open("../input", "r", encoding="utf-8") as file:
	instructions = file.read().strip()
	for i in instructions:
		if i == colors[current_index]:
			step_count +=6
		else:
			while colors[current_index] != i:
				step_count += 1
				current_index += 1
				if current_index >= len(colors):
					current_index = 0
print(step_count)
