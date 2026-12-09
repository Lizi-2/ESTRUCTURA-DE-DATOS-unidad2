#Estatica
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
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None
    else:
        elementoE = pila.pop()
        print("Se a eliminado correctamente " ,elementoE )
        return elementoE

def peek():
    if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1]
#Dinamica
pilad = []

def isEmpty1(pilad):
    return len(pilad) == 0


def push1(pilad,elementos):
    pilad.append(elementos)
    print("Apilado", elementos)

def pop1(pilad):
    if isEmpty1(pilad):
        print("La pila esta vacia no se puede eliminar")
        return None
    return pilad.pop()


def peek1(pilad):
    if isEmpty1(pilad):
        return "La pila esta vacia no se puede eliminar"
    return pilad[-1]

def tamaño(pilad):
    return len(pilad)   
    

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- PILA ESTATICA")
    print("2.- PILA DINAMICA ")
    print("3.- SALIR")
   
    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
     while True:
        print("***PILA ESTATICA***")
        print("1.- AGREGAR")
        print("2.- CIMA ")
        print("3.- LLENO?")
        print("4.- VACIO?")
        print("5.- ELIMINAR")
        print("6.- SALIR")

        opcion = input("SELECCIONA UNA OPCION: ")
        if opcion == "1":
            elemento = input("Ingresa un elemento a la pila: ")
            push (elemento)
            print(pila)
            
        elif opcion == "2":
            print("La cima es: ",peek())
            print(pila)
                   
        elif opcion == "3":
           print("¿La pila esta llena? ",isFull())
           print(pila)
                 
        elif opcion == "4":
           print("¿La pila esta vacia? ",isEmpty())
           print(pila)
        elif opcion == "5":
          pop()
          print(pila)
        elif opcion == "6":
          print("HAS SALIDO CORRECTAMENTE")    
          break
        else:
          print("VALOR INCORRECTO")

    elif opcion == "2":
        while True:
         print("***PILA DINAMICA***")
         print("1.- AGREGAR")
         print("2.- TAMAÑO")
         print("3.- VACIO?")
         print("4.- CIMA")
         print("5.- ELIMINAR")
         print("6.- SALIR")

         opcion = input("SELECCIONA UNA OPCION: ")


         if opcion == "1":
          elementos = input("Ingresa un elemento a la pila: ")
          push1 (pilad,elementos)
          print(pilad)

         elif opcion == "2":
            print("El tamaño es: ",tamaño(pilad))

         elif opcion == "3":  
            print("¿La pila esta vacia? ",isEmpty1(pilad))
            print(pilad)
          
         elif opcion == "4":
            print("La cima es: ",peek1(pilad))
            print(pilad)
           
         elif opcion == "5":
            print("Elemento despilado: ",pop1(pilad))
            print(pilad)
           
         elif opcion == "6":  
           print("HAS SALIDO CORRECTAMENTE")    
           break
         else:
           print("VALOR INCORRECTO")
    elif opcion == "3":
       print("HAS SALIDO CORRECTAMENTE")
       break
    else:
      print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
