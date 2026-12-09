#definir cola
cola = []

#agregar elemento
def enqueue(elemento):
    cola.append(elemento)
    print("se ha agregado correctamente ",elemento)

#eliminar elemento
def dequeue():
    if len(cola) == 0:
        print("No se puede eliminar, la cola esta vacia")
    else:
        eli = cola.pop(0)
        print("Se a eliminado correctamente ",eli)

def front():
    if len(cola)==0:
        print("la cola esta vacia")
    else:
        print("El elemento del frente es: ",cola[0])        

def rear():
    if len(cola)==0:
        print("la cola esta vacia")
    else:
        print("El elemento final es: ",cola[-1])  

def mostrar():
    print(cola)


numero = int(input("Ingresa la cantidad de datos que deseas agregar: "))    
for i in range(numero):
    elemento = input("Ingresa el dato que deseas agregar: ")
    enqueue(elemento)    

mostrar()    

#Lizette Vázquez Cortes 
    

