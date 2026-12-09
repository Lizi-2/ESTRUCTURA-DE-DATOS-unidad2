# crear cola
cola = []
capacidad = int(input("ingresa la capacidad: "))
for i in range(capacidad):
    nombre = input("ingresa un nombre: ")
    cola.append(nombre)
print(cola)

#descolar
att = cola.pop(0)
print(att)
print(cola)

#ver quien es el siguiente en salir 
if len(cola)>0:
    siguiente = cola[0]
    cola.pop(0)
    print("El siguiente es: ", siguiente)
print(cola)

print("personas restantes en mi cola: ",len(cola))

print("---------------------------------------")
#eliminar a todos
cola1=["jose","guadalupe","lupillo"]
while cola1:
    eliminar =cola1.pop(0)
    print("el valor es: ",eliminar)
print("la cola esta vacia")

#Lizette Vázquez Cortes 
    
