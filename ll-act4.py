class colaDinamica:
    def __init__(self):
        self.colad = []

    def enqueue(self, elemento):
        self.colad.append(elemento)
        print("se a agregado correctamente: ",elemento)

    def dequeue(self):
        if len(self.colad) == 0:
            print("la cola esta vacia")
        else:
            eliminar = self.colad.pop(0)
            print("se a eliminado correctamente: ",eliminar)

    def front(self):
        if len(self.colad)==0:
            print("la cola esta vacia")
        else:
            print("el elemento del frente es: ",self.colad[0])

    def rear(self):
        if len(self.colad)==0:
            print("la cola esta vacia")
        else:
            print("el elemento final es: ",self.colad[-1])

    def mostrar(self):
        print(self.colad)

class ColaEstatica:
    def __init__(self,capacidad):
        self.capacidad = capacidad
        self.cola = [ None] * capacidad
        self.frente = 0
        self.final = 0
        self.tamano = 0


    def enqueque (self,elemento):
        if self.tamano == self.capacidad:
            print("Error, la cola esta llena")
            return False


        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad 
        self.tamano += 1
        return True

    def dequeue(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar")
            return None

        elemento = self.cola[self.frente] 
        self.cola[self.frente] = None
        self.frente = (self.final + 1) % self.capacidad 
        self.tamano -= 1
        return elemento
   
    def front(self):
        if len(self.cola)==0:
            print("la cola esta vacia")
        else:
            print("el elemento del frente es: ",self.cola[0])

    def rear(self):
        if len(self.cola)==0:
            print("la cola esta vacia")
        else:
            print("el elemento final es: ",self.cola[-1])         
   
    def mostrar(self):
        if self.tamano == 0 :
            print("la cola esta vacia")
            return
        elementos = []
        indice = self.frente
        for _ in range(self.tamano):
            elementos.append(self.cola[indice])
            indice = (indice +1)% self.capacidad

        print("La cola ordenada es: ",elementos)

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
    print("1.- PILA")
    print("2.- COLA")
    print("3.- SALIR")

    opcion = input("SELECCIONA UNA OPCION: ")
    if opcion == "1":
     
      while True:
         print("-----MENU PILA-----")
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
                 print("6.- MOSTRAR")
                 print("7.- SALIR")

                 opcion = input("SELECCIONA UNA OPCION: ")
             
                 if opcion == "1":
                   elemento = input("Ingresa un elemento a la pila: ")
                   push (elemento)
                  
            
                 elif opcion == "2":
                   print("La cima es: ",peek())
                   
                   
                 elif opcion == "3":
                   print("¿La pila esta llena? ",isFull())
                   
                 
                 elif opcion == "4":
                    print("¿La pila esta vacia? ",isEmpty())
                  
                 elif opcion == "5":
                    pop()
                    
                 elif opcion == "6":
                   print(pila)
                 elif opcion == "7":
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
                 print("6.- MOSTRAR")
                 print("7.- SALIR")

                 opcion = input("SELECCIONA UNA OPCION: ")


                 if opcion == "1":
                     elementos = input("Ingresa un elemento a la pila: ")
                     push1 (pilad,elementos)
         
                 elif opcion == "2":
                     print("El tamaño es: ",tamaño(pilad))

                 elif opcion == "3":  
                     print("¿La pila esta vacia? ",isEmpty1(pilad))
         
          
                 elif opcion == "4":
                     print("La cima es: ",peek1(pilad))
          
                 elif opcion == "5":
                     print("Elemento despilado: ",pop1(pilad))
           
           
                 elif opcion == "6": 
                     print(pilad)

                 elif opcion == "7": 
                     print("HAS SALIDO CORRECTAMENTE")    
                     break
                 else:
                   print("VALOR INCORRECTO")
         elif opcion == "3":
              print("HAS SALIDO CORRECTAMENTE")
              break
         else:
             print("VALOR INCORRECTO")


    elif opcion == "2":

     while True:

         print("-----MENU COLA-----")
         print("1.- COLA ESTATICA")
         print("2.- COLA DINAMICA")
         print("3.- SALIR")

         opcion = input("SELECCIONA UNA OPCION: ")

 

         if opcion == "1":
             capacidad = int(input("Ingresa la capacidad de la cola: "))
             mi_cola = ColaEstatica(capacidad)
             while True:
                 print("-----MENU COLA ESTATICA-----")
                 print("1.- AGREGAR")
                 print("2.- FRONT")
                 print("3.- REAR")
                 print("4.- ELIMINAR")
                 print("5.- MOSTRAR")
                 print("6.- SALIR")

                 opcion = input("SELECCIONA UNA OPCION: ")


                 if opcion == "1":
                     dat = input("Ingresa los datos separados por un espacio: ")
                     elemento = dat.split()

                     for i in elemento:
                        mi_cola.enqueque(i)

                 elif opcion == "2":
                     mi_cola.front()
         
                 elif opcion == "3":
                     mi_cola.rear()

                 elif opcion == "4":
                     print("El elemento eliminado es: ", mi_cola.dequeue())

                 elif opcion == "5":
                     mi_cola.mostrar()
                 elif opcion == "6":
                     print("---HAS SALIDO CORRECTAMENTE---")
                     break
                 else: 
                     print("VALOR INCORRECTO")
  
         elif opcion == "2":
             micola = colaDinamica()
             while True:
                 print("-----MENU COLA DINAMICA-----")
                 print("1.- AGREGAR")
                 print("2.- FRONT")
                 print("3.- REAR")
                 print("4.- ELIMINAR")
                 print("5.- MOSTRAR")
                 print("6.- SALIR")

                 opcion = input("SELECCIONA UNA OPCION: ")
                 if opcion == "1":
                     xy = input("Ingresa un valor separado por espacio: ")
                     yx = xy.split()

                     for i in yx:
                        micola.enqueue(i)


                 elif opcion == "2":
                     micola.front()
         
                 elif opcion == "3":
                     micola.rear()

                 elif opcion == "4":
                     micola.dequeue()

                 elif opcion == "5":
                     micola.mostrar()
                 elif opcion == "6":
                     print("---HAS SALIDO CORRECTAMENTE---")
                     break
                 else: 
                    print("VALOR INCORRECTO")

    
    elif opcion == "3":    
      print("-----HAS SALIDO-----")
      break
    else:
        print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
