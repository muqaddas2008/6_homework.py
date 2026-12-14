sonlar = [3, 1, 3, 2, 1]

natija = []
korilgan = set()

for son in sonlar:
    if son not in korilgan:
        natija.append(son)
        korilgan.add(son)


print(natija)        