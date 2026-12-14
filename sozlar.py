gap1 = input("1-gap: ")
gap2 = input("2-gap: ")

gap_1 = gap1.lower()
gap_2 = gap2.lower()

s1 = set(gap_1.split())
s2 = set(gap_2.split())

print(s1.symmetric_difference(s2))

