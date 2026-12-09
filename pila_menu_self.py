class Pila:
    def __init__(self):
        self.elementos = []

    def push(self):
        numero=int(input("ingresa un dato numerico: " ))
        self.elementos.append(numero)
        print("Numero copilado correctamente")

    def pop(self):
        if len(self.elementos)==0:
           print("La pila esta vacia")
        else:
            numero = self.elementos.pop()
            print("Numero despilado: ",numero)   


    def mostrar(self):
        print("La pila es: ",self.elementos)


jg = Pila()

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- INSERTAR")
    print("2.- ELIMINAR")
    print("3.- MOSTRAR")
    print("4.- SALIR")   

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        jg.push()

    elif opcion == "2":
        jg.pop()
   
    elif opcion == "3":
       jg.mostrar
    
    elif opcion == "4":
        print("HAZ SALIDO")
        break     
    else:
        print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
