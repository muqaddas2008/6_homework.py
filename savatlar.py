savat = {"coffee": 1, "shirinlik": 2}

menyu = {"coffee": 5000, "shirinlik": 50000}

jami = 0

for mahsulot, son in savat.items():
    jami += menyu[mahsulot] * son

print("Umumiy summa:", jami)