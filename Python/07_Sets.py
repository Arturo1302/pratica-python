my_set = set()
my_other_set = {}
print(type(my_set))  # Tipo de dato set
print(type(my_other_set))  # Tipo de dato dict (diccionario)    


my_other_set = {"Arturo", "Ojeda", 22, 35, 24, 67, 89}
print(my_other_set) 
print(type(my_other_set))  

my_other_set.add("Nuevo elemento")  # Agrega un nuevo elemento al set
print(my_other_set)

my_other_set.add("Arturo")  # No agrega el elemento porque ya existe en el set
print(my_other_set) 

my_other_set.remove(22)  # Elimina el elemento 22 del set
print(my_other_set)   

my_other_set.clear()  # Elimina todos los elementos del set 
print(my_other_set) 

print(len(my_other_set))  # Longitud del set después de limpiar 

# Los sets son mutables, se pueden modificar, agregar o eliminar elementos  

del my_set  # Elimina el set completo   
# los sets no permiten elementos duplicados y no mantienen un orden específico  
print("="*50)   
