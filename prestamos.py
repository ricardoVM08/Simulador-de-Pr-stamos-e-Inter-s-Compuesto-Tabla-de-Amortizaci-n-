print("=== SIMULADOR DE PRÉSTAMOS ===")

while True:
    try:
        P = float(input("Monto del préstamo: "))
        if P > 0:
            break
        print("Debe ser mayor que cero")
    except ValueError:
        print("Escribe solo números")

while True:
    try:
        tasa_anual = float(input("Tasa de interés anual (%): "))
        if tasa_anual > 0:
            break
        print("Debe ser mayor que cero")
    except ValueError:
        print("Escribe solo números")

while True:
    try:
        n = int(input("Número de meses: "))
        if n > 0:
            break
        print("Debe ser mayor que cero")
    except ValueError:
        print("Escribe solo números enteros")

i = tasa_anual / 100 / 12
C = P * i / (1 - (1 + i) ** -n)

print("\nCuota mensual:", round(C, 2))
print("\nMes | Cuota | Interés | Abono a Capital | Saldo Restante")

saldo = P
for mes in range(1, n + 1):
    interes = saldo * i
    abono = C - interes
    saldo = saldo - abono
    if mes == n:
        saldo = 0
    print(mes, "|", round(C, 2), "|", round(interes, 2), "|", round(abono, 2), "|", round(saldo, 2))
