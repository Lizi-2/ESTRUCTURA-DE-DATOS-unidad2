pila = []

def isEmpty(pila):
    return len(pila) == 0


def push(pila,elemento):
    pila.append(elemento)
    print("Apilado", elemento)

def pop(pila):
    if isEmpty(pila):
        print("La pila esta vacia no se puede eliminar")
        return None
    return pila.pop()



def peek(pila):
    if isEmpty(pila):
        return "La pila esta vacia no se puede eliminar"
    return pila[-1]

def tamaño(pila):
    return len(pila)

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- AGREGAR")
    print("2.- VACIO")
    print("3.- CIMA")
    print("4.- ELIMINAR")
    print("5.- MOSTRAR")

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        elemento = input("Ingresa un elemento a la pila: ")
        push (pila,elemento)

    elif opcion == "2":
       
     print("¿La pila esta vacia? ",isEmpty(pila))
     
    elif opcion == "3":
        print("La cima es: ",peek(pila))
    elif opcion == "4":
    
      print("Elemento despilado: ",pop(pila))
    elif opcion == "5":
        print(pila)    
        break
    else:
        print("VALOR INCORRECTO")
#Lizette Vázquez Cortes 
    


    
























    
