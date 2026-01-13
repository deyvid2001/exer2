
valor = float(input("Informe a temperatura: "))
origem = input("Informe a unidade de origem (C/F/K): ")
destino = input("Informe a unidade de destino (C/F/K): ")

if origem == "c":
    temp = valor
elif origem == "f":
    temp = (valor - 32) * 5/9
elif origem == "k":
    temp = valor - 273.15
else:
    print("Unidade de origem inválida. Use C, F ou K.")

if temp is not None:
    if destino == "c":
        resultado = temp
    elif destino == "f":
        resultado = temp * 9/5 + 32
    elif destino == "k":
        resultado = temp + 273.15
    else:
        print("Unidade de destino inválida. Use C, F ou K.")

    if resultado is not None:
        print(f"{valor}°{origem} = {resultado:.2f}°{destino}")
