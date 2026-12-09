class colaDinamica:
    def __init__(self):
        self.cola = []

    def enqueue(self, elemento):
        self.cola.append(elemento)
        print("se a agregado correctamente: ",elemento)

    def dequeue(self):
        if len(self.cola) == 0:
            print("la cola esta vacia")
        else:
            eliminar = self.cola.pop(0)
            print("se a eliminado correctamente: ",eliminar)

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
        print(self.cola)

mi_cola = colaDinamica()

xy = input("Ingresa un valor separado por espacio: ")
yx = xy.split()

for i in yx:
    mi_cola.enqueue(i)

mi_cola.mostrar()

mi_cola.dequeue()

mi_cola.mostrar()

#Lizette Vázquez Cortes 
    
