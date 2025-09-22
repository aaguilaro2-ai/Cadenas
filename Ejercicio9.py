"""Ejercicio 9
Escribir un programa que pregunte al usuario la fecha de su nacimiento
en formato dd/mm/aaaa y muestra por pantalla, el día, el mes y el año.
Adaptar el programa anterior para que también funcione cuando el día
o el mes se introduzcan con un solo carácter."""

fecha = input("Escribe tu fecha de nacimiento (dd/mm/aaaa): ")
partes = fecha.split("/")
print("Día:", partes[0])
print("Mes:", partes[1])
print("Año:", partes[2])
