"""Feladat: Osztályzatok átlagának kiszámítása

Írj egy programot, amely:

Bekér 5 darab dolgozatpontszámot (0 és 100 között).
Eltárolja őket egy listában.
Kiszámolja az átlagukat.
Kiírja a legmagasabb pontszámot.
Megszámolja, hány dolgozat sikerült legalább 50 pontosra."""

results = []
for i in range(5):
	results.append(int(input("Add meg az " + str(i + 1) +". pontszámot:\n")))

sum_of_r=0
successf = 0
for i in results:
	sum_of_r += i
	if i > 50: successf += 1

mean_of_r = sum_of_r / len(results)

print("A dolgozatok átlaga: " + str(mean_of_r))
print("A legmagasabb pontszámú dolgozat: " + str(max(results)))
print("A sikeres dolgozatok száma: " + str(successf))
input()