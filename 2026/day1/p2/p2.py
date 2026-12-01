
freq = {}
with open("../input", "r", encoding="utf-8") as file:
	lines = file.read().splitlines()
	for l in lines:
		l_int = int(l)
		if l_int not in freq:
			freq[l_int] = 1
		else:
			freq[l_int] += 1
bottom_three = sorted(freq, key=freq.get, reverse=False)[:3]
print(bottom_three[0]*bottom_three[1]*bottom_three[2])
