# listas en python 
# las listas son datos que tienen como caracteristicas ser mutables 
# # las listas son ordenadas 
# las listas se definen con llaves []
# ejemplo
estudiante = ["ERIK","ZULETA","ANGIE","KAROL"]
print(estudiante) #imprimir la lista 
print(len(estudiante)) #imprimir la cantidad de datos de la lista
print(estudiante[2]) # imprimir la posicion de la lista que se solicita
estudiante[2] = "LORENA" # cambiar datos de la lista (modificar o mutar una lista)
print(estudiante) # se imprime nuevamente la lista
estudiante.append("DIEGO") # APPEND SIRVE PARA AGREGAR UN DATO A LA LINEA
print(estudiante)
estudiante.remove("ERIK") # REMOVE SIRVE PARA ELIMINAR UN DATO DE LA LISTA
print(estudiante)
del estudiante [3] # del sirve para remove una posicion
print(estudiante)
print("mostrar todas las frutas")
for estudiante in estudiante:
    print(" ",estudiante)
#===================================================
#====================== TUPLAS ========================
#==============================================
#LAS TUPLAS SON ORDENADAS
#LAS TUPLAS NO SON MUTABLES
#LAS TUPLAS SE DEFINEN CON ()
#EJEMPLO
equipos = ("NACIONAL", "MILLONARIOS", "SANTAFE", "JUNIOR", "AMERICA", "TOLIMA")
print(equipos)
print("el equipo es " ,equipos[3]) # muestra la pocion del dato de la lista



