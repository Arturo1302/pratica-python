my_dict = dict()
my_other_dict = {}
print(type(my_dict))
print(type(my_other_dict))  

my_other_dict = { # Crear un diccionario con datos
    "Nombre": "Arturo",
    "Apellido": "Ojeda",
    "Edad": 28, 
    "Carrera": "Ingeniería" 
}
print(my_other_dict)
print(my_other_dict["Nombre"]) 
print(my_other_dict["Edad"])

my_other_dict["Apellido"] = "Tarazona" # Modificar un valor
print(my_other_dict["Apellido"])    

my_other_dict["Universidad"] = "UTS" # Agregar un nuevo par clave-valor    
print(my_other_dict)

del my_other_dict["Carrera"] # Eliminar un par clave-valor
print(my_other_dict)    

print(my_other_dict.items()) # Obtener los elementos del diccionario

my_other_dict.keys()  # Obtener las claves del diccionario      

my_other_dict.values() # Obtener los valores del diccionario    

my_other_dict.clear() # Limpiar el diccionario

my_other_dict.get("Nombre") # Obtener el valor de una clave específica

print(my_other_dict.pop("Apellido")) # Eliminar un par clave-valor y obtener su valor

my_other_dict.update({"Edad": 29}) # Actualizar el valor de una clave específica

my_other_dict.fromkeys(("Nombre", "Apellido")) # Crear un nuevo diccionario con claves especificadas y valores None 

my_other_dict.copy() # Crear una copia del diccionario

