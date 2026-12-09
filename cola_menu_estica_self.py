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
        self.final = (self.final + 1) % self.capacidad #metodo circular para agregar todo a la cola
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


mi_cola = ColaEstatica(3)
num = 3

while True:
  print("--- MENU INSERTAR ---")
  print("1.- Agregar ")
  print("2.- Eliminar")
  print("3.- Mostrar")
  print("4.- Salir")


  opcion = input("SELECCIONA UNA OPCION: ")

  if opcion == "1":
      numero = int(input("Ingresa la cantidad de datos que deseas agregar: "))
      if numero > num:
         print("supera la capacidad maxima")
      else:     
         for i in range(numero):
           dato = input("Ingresa el dato que deseas agregar: ")
           mi_cola.enqueque(dato)
            
  elif opcion == "2": 
      print("El elemento eliminado es: ",mi_cola.dequeue())
      mi_cola.mostrar()         
  elif opcion == "3":
       mi_cola.mostrar()    
  elif opcion == "4": 
      print("HAS SALIDO CORRECTAMENTE")
      break      
  else:
      print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
