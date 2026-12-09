cola = []
print("La cola inicial es: ",cola)

#enqueue
cola.append("A")
print("Se agrego correctamente ",cola)
cola.append("B")
print("Se agrego correctamente ",cola)
cola.append("C")
print("Se agrego correctamente ",cola)
cola.append("D")
print("Se agrego correctamente ",cola)
cola.append("E")
print("Se agrego correctamente ",cola)

#dequeue
eliminar = cola.pop(0)
print("Se elimino correctamente ",eliminar)
print(cola)

if len(cola)== 0 :
    print("la cola esta vacia")
else: 
    print("Tiene elementos")

numero = int(input("Ingresa la cantidad de datos que deseas agregar: "))    
for i in range(numero):
    dato = input("Ingresa el dato que deseas agregar: ")
    cola.append(dato)    
print(cola)    

#Lizette Vázquez Cortes 
    
