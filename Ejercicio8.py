"""Ejercicio 8
Escribir un programa que pregunte por consola el precio de un producto
 en euros con dos decimales y muestre por pantalla el número de euros
 y el número de céntimos del precio introducido."""

precio = input("Escribe el precio en euros (ejemplo 45.67): ")
partes = precio.split(".")
print("Euros:", partes[0])
print("Céntimos:", partes[1])
