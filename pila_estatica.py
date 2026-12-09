#pila estatica
capacidad_maxima = 3
pila = []

#isempy
if len(pila) == 0:
    print("Tu pila esta vacia")
else:
    print("Tiene valor")

#push
elemento_agregado = [4,6,8]
for elemento in elemento_agregado:
    if len(pila) == capacidad_maxima: #isfull
        print("No puedes agregar mas")
    else:
        pila.append(elemento)
        print("Se inserto el valor")

print(pila)
#verificar estado de la pila
if len(pila) == capacidad_maxima:
    print("La pila alcanzo su capacidad maxima")
else:
    print("La pila aun tiene capacidad")

#peek/top
if len(pila) > 0:
    cima = pila[-1]
    print("El elemento de la cima es: ",cima)

#pop
if len(pila)== 0:
    print("No puedes eliminar nada, la pila esta vacia")
else:
    elemento_eliminados = pila.pop()
    print("El elemento eliminado es: ",elemento_eliminados)
print(pila)        


#Lizette Vázquez Cortes 
    
