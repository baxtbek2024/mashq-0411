#1-misol
numbers = [-3, -1, 0, 2, 4, -5, 6]
musbat_kvadrat = [x**2 for x in numbers if x > 0]
print(musbat_kvadrat)

#2-misol
bolinadigan_3 = [x for x in range(1, 51) if x % 3 == 0]
print(bolinadigan_3)

#3-misol
satr = input("Satr kiriting: ")
katta_harflar = [harf.upper() for harf in satr]
print(katta_harflar)

#4-misol
sonlar = [1, 3, 6, 9, 2, 10]
katta_5 = [x for x in sonlar if x > 5]
print(katta_5)

#5-misol
tub_sonlar = [x for x in range(2, 101) if all(x % i != 0 for i in range(2, int(x**0.5)+1))]
print(tub_sonlar)

#6-misol
satr = input("Satr kiriting: ")
unli_harflar = [harf for harf in satr if harf.lower() in 'aeiou']
print(unli_harflar)

#7-misol
sonlar = [2, 4, 6, 8]
indeks_kopaytir = [son * i for i, son in enumerate(sonlar)]
print(indeks_kopaytir)

#8-misol
royxat = [int(x) for x in input("Sonlarni probel bilan kiriting: ").split()]
juft_ikki = [x*2 for x in royxat if x % 2 == 0]
print(juft_ikki)

#9-misol
satrlar = ["kitob", "olma", "dasturlash", "sun’iy", "intellekt"]
uzun_satrlar = [s for s in satrlar if len(s) >= 5]
print(uzun_satrlar)

#10-misol
toq_kvadrat = [x**2 for x in range(1, 21) if x % 2 != 0]
print(toq_kvadrat)

