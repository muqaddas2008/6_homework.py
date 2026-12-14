n = int(input("Nechta son kiritasiz: "))

sonlar = []

for i in range(n):
    son = int(input(f"{i+1}-sonni kirgizing: "))
    sonlar.append(son)

s = set(sonlar) 

if len(sonlar) != len(s):
    print("Sonlar takrorlangan! Ular: ")

    for son in s:
        if sonlar.count(son)>1:
            print(son)
else:
    print("Sonlar takrorlanmagan!")            