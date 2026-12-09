pila = []

def isEmpty(pila):
    return len(pila) == 0


def push(pila,elemento):
    pila.append(elemento)
    print("Apilado", elemento)

def pop(pila):
    if isEmpty(pila):
        print("La pila esta vacia no se puede eliminar")
        return None
    return pila.pop()

def peek(pila):
    if isEmpty(pila):
        return "La pila esta vacia no se puede eliminar"
    return pila[-1]

def tamaño(pila):
    return len(pila)



push(pila, 2)

#Lizette Vázquez Cortes 
    
