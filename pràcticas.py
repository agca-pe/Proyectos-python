import numpy as np

#EJERCICIOS DE PRINCIPIANTE

#EJERCICIO 1
"""
TC=float(input("ingrese una temperatura en ºC: "))
TK=TC+273.15
TF=(TC*1.8)+32

print(f"la temperatura en K es {TK:.2f}  y la temperatura en F es {TF:.3f}")
"""
#EJERCICIO 2
"""
try:
    pH=float(input("ingrese el pH: "))

    if pH==7:
        print ("neutro")
    elif 0<=pH<7:
        print ("àcido")
    elif 7<pH<=14:
        print ("bàsico")
    else:
        print("fuera de rango")

except ValueError:
    print("No es un numero")

"""

#EJERCICIO 3
T0=float(input("ingrese la temperatura: "))
Tamb=25
k=0.1

for t in range(10):
    T=Tamb+(T0-Tamb)*np.exp(-k*t)
    print(f"{T:.0f}")

