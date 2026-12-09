pila =[]
#pila.append("Jose")
#print(pila)
#pila.append("Luis")
#print(pila)
#pila.append("Guadalupe")
#print(pila)

capacidad = 5
for i in range(capacidad):
    nombre = input("ingresa un nombre: ")
    pila.append(nombre)
print(pila)

eliminar = pila.pop()
print("El elemento eliminado es: ", eliminar)
print("La pila final es: ",pila)

#Lizette Vázquez Cortes 
    
