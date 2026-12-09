pila = []

pila.append(10)
pila.append(20)
print("La pila despues de apilar: ",pila)

if len(pila) > 0:
    elemento = pila.pop()
    print("Elemento despilado: ",elemento)

print ("la pila actual es: ", pila)

if len(pila) > 0:
    tope = pila[-1]
    print("la cima es: ",tope)


esta_vacia = len(pila) == 0
print("La pila esta vacia?: ",esta_vacia)

tamaño = len(pila)
print("El tamaño es: ",tamaño)

#Lizette Vázquez Cortes 
    
