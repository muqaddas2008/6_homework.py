ovozlar = ["Zarina", "Dilshoda", "Anvar", "Laziza", "Aziz"]

natija = {}

for ism in ovozlar:
    if ism in natija:
        natija[ism] += 1
    else:
        natija[ism] = 1

print(natija)

golib = ""
eng_kop = 0

for ism, ovoz in natija.items():
    if ovoz > eng_kop:
        eng_kop = ovoz
        golib = ism

print("G'olib:", golib)
print("Ovozlar soni:", eng_kop)