capacidad_maxima = int(input("Ingresa la capacidad: "))
pila = []

#elementos
#isempty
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
        print("Se a eliminadocorrectamente " ,elementoE )
        return elementoE

def peek():
    if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1]

print("¿La pila esta vacia? ",isEmpty())
push(10)
push(20)
push(30)
push(40)
push(50)
print(pila)
print("¿La pila esta llena? ", isFull())
print("La cima es: ",peek())
pop()
print(pila)

for i in range(capacidad_maxima):
    agregar = int(input("Agrega un valor: "))
    push(agregar)
print(pila)

push

#Lizette Vázquez Cortes 
    
