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
    
        
