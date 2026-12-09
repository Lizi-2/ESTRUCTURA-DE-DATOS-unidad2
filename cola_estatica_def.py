capacidad = 4
cola = []

def enqueue(elemento):
    global cola
    if len(cola)==capacidad:
     print("ISFULL ¡ERROR! No puedes agregar", elemento)
    else:    
       cola.append(elemento)
       print("Añadido", elemento)

def dequeue():
   global cola
   if len(cola) == 0 :
      print("ISEMPTY! Esta vacia, no puedes eliminar")
   else:
      eliminado = cola.pop(0)
      print("DEQUEUE el elemento eliminado es: ",eliminado)

def mostrar_extremos():
   if len(cola) == 0 :
         print("ISEMPTY! Esta vacia, no puedes eliminar")
   else:
        print("FRONT El primer elemento es: ",cola[0])    
        print("REAR El ultimo elemento es: ",cola[-1]) 

dato =  input("Ingresa los numeros con un espacio: ")
elementos = dato.split()  
for elemento in elementos:
   enqueue(elemento)

print(cola)
mostrar_extremos()
dequeue()
print(cola)     

#Lizette Vázquez Cortes 
    
