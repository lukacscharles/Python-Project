"""Írj egy is_even() nevű függvényt, amely:

kap egy egész számot paraméterként,
visszaadja, hogy a szám páros-e (True vagy False).

Ezután:

Kérj be a felhasználótól 5 egész számot.
Tárold őket egy listában.
A függvény segítségével számold meg, hány páros számot adott meg a felhasználó.
Írd ki az eredményt."""

def is_even():
	x=input("Adjon meg egy számot!")
	if x == "":
		return
	elif int(x) % 2 == 0:
		print("páros")
	else:
		print("páratlan")
	is_even()

is_even()