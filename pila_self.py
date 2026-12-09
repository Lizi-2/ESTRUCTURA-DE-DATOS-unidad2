#self:sirve para que los metodos puedan acceder a los datos y funciones mas rapido
class Pila:
    def __init__(self):
        self.elementos = []

    def push(self,dato):
        self.elementos.append(dato)

    def mostrar(self):
        print(self.elementos)

liz = Pila()
liz.push(10)
liz.mostrar()

#Lizette Vázquez Cortes 
    
