capacidad_maxima = 5
pila = []
def isEmpty():
   return len(pila) == 0  

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento: ",elemento)

def pop():
    if isEmpty():
        print("Se a eliminado correctamente")
        return None
    else:
        elementoE = pila.pop()
        print("Se a eliminado correctamente: " ,elementoE )
        return elementoE

def peek():
    if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1]

while True:
    print("-----MENU PILA-----")
    print("1.- INGRESAR")
    print("2.- ¿PILA VACIA?")
    print("3.- ¿PILA LLENA?")
    print("4.- CIMA DE LA PILA")
    print("5.- ELIMINAR")
    print("6.- MOSTRAR")
    print("7.- SALIR")

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        elemento = input("Ingresa un elemento a la pila: ")
        push (elemento)

    elif opcion == "2":
     print("¿La pila esta vacia?: ",isEmpty())
       
    elif opcion == "3":
     print("¿La pila esta llena?: ",isFull()) 
    elif opcion == "4":
        print("La cima es: ",peek())
    elif opcion == "5":
        pop()
    elif opcion == "6":
        print(pila) 
    elif opcion == "7":
        print("---HAS SALIDO--- ")              
        break
    else:
        print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
