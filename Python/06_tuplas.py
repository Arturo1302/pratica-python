my_tuple = tuple()
my_other_tuple =()

my_tuple= (35, 24, 67, 89, "Arturo", "Ojeda")
print(my_tuple)
print(type(my_tuple))

print( my_tuple[1] )  # Acceder al elemento en la posición 1

print( my_tuple.count(24) )  # Cuenta cuantas veces aparece el valor 24 en la tupla 

# Las tuplas son inmutables, no se pueden modificar, agregar o eliminar elementos
my_tuple.index("Arturo")  # Devuelve la posición del elemento "Arturo"
print( my_tuple.index("Arturo"))   

print( len(my_tuple) )  # Longitud de la tupla  
# Desempaquetado de tuplas

name, surname, age, height, first_name, last_name = my_tuple    
print(name)
print(surname)          
print(age) 
print(height)       
print(first_name)
print(last_name)        
print("="*50)   
# Solo se puede hacer desempaquetado si la cantidad de variables es igual a la cantidad de elementos en la tupla
