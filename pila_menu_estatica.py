capacidad = int(input("Ingresa la capacidad maxima de datos: "))
pila = []
def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad

def push(elemento):
    if isFull():
        print("No se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None #nulo
    else:
        elementoE = pila.pop()
        print("Se a eliminadocorrectamente " ,elementoE )
        return elementoE

def peek():
    if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1] #mostrar el ultimo dato de la pila

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- AGREGAR")
    print("2.- VACIO")
    print("3.- LLENO")
    print("4.- CIMA")
    print("5.- ELIMINAR")
    print("6.- MOSTRAR")

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        elemento = input("Ingresa un elemento a la pila: ")
        push (elemento)

    elif opcion == "2":
       
     print("¿La pila esta vacia? ",isEmpty())

    elif opcion == "3":
     print("¿La pila esta llena? ",isFull())
     
    elif opcion == "4":
        print("La cima es: ",peek())
    elif opcion == "5":
        pop()
    elif opcion == "6":
        print(pila)    
        break
    else:
        print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    

    
