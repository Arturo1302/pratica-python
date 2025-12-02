my_list = list("123")
my_other_list = []

print (len(my_list)) # Longitud de la lista
print (len(my_other_list)) # Longitud de la lista vacia

my_list= [35, 24, 67, 89, 24, 12]
print (len(my_list))    # Longitud de la lista
print (type(my_list)) # Tipo de dato
print (my_list)

print (my_list[1]) # Acceder al elemento en la posición 1
print (my_list.count(24))
print("="*50)

my_other_list= ["arturo", "Ojeda", 22]
print (my_other_list)

my_list.extend(my_other_list) # Extiende la lista agregando los elementos de otra lista
print (my_list) 

my_list.index("arturo") # Devuelve la posición del elemento
print (my_list.index("arturo"))

my_list.append("nuevo elemento") # Agrega un nuevo elemento al final de la lista
print (my_list)

my_list.insert(1, "elemento en la posición 1") # Inserta un elemento en la posición 1
print (my_list) 

my_list.remove(24) # Elimina la primera aparición del elemento 24
print (my_list) 

my_list.pop() # Elimina el último elemento de la lista
print (my_list)   

my_list.clear() # Elimina todos los elementos de la lista
print (my_list) 

print (len(my_list)) # Longitud de la lista después de limpiar  
# Las listas son mutables, se pueden modificar, agregar o eliminar elementos    

del my_other_list[1] # Elimina el elemento en la posición 1
print (my_other_list)   