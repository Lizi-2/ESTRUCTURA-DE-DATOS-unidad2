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

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- AGREGAR")
    print("2.- CONSULTAR EXTREMOS")
    print("3.- ELIMINAR")
    print("4.- MOSTRAR")
    print("5.- SALIR")    

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        dato =  input("Ingresa los numeros con un espacio: ")
        elementos = dato.split()  
        for elemento in elementos:
          enqueue(elemento)
    elif opcion == "2":
       mostrar_extremos()      
    elif opcion == "3":   
       dequeue()    
    elif opcion == "4":      
       print("La cola es: ", cola)
    elif opcion == "5":
       print("HAS SALIDO CORRECTAMENTE")
       break 
    else:
       print("VALOR INCORRECTO")   

#Lizette Vázquez Cortes 
    
