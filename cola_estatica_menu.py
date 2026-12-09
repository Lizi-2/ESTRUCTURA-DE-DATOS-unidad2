capacidad = 5
cola = []

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.- AGREGAR")
    print("2.- CONSULTAR EL PRIMER ELEMENTO")
    print("3.- CONSULTAR EL ULTIMO ELEMENTO")
    print("4.- ELIMINAR")
    print("5.- MOSTRAR")
    print("6.- SALIR")    

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        numeros = input("Ingresa los numeros con un espacio: ")
        separacion = numeros.split()

        for numero in separacion:
            if len(cola)==capacidad:
             print("ISFULL ¡ERROR! No puedes agregar", numero)
            else:
               cola.append(numero)
               print("Añadido", numero)

     

    elif opcion == "2":
       if len(cola) == 0:
         print("ISEMPTY ! La cola esta vacia")
       else:
         print("El primer elemento es: ",cola[0])
   
    elif opcion == "3":   
        if len(cola) == 0:
          print("ISEMPTY ! La cola esta vacia")
        else:
         print("El ultimo elemento es: ",cola[-1])     
   
    elif opcion == "4":  

       if len(cola) == 0:
          print("ISEMPTY ! La cola esta vacia")
       else:
          eliminado = cola.pop(0)
          print("DEQUEUE Eliminado: ",eliminado) 

    elif opcion == "5":
       print("La cola es: ",cola) 

    elif opcion == "6":
       print("HAS SALIDO CORRECTAMENTE")     
       break
   
    else:
        print("VALOR INCORRECTO")   

#Lizette Vázquez Cortes 
    
