def comprobar_vacio (texto): #Verificar str vacios
    if texto == "":
        print("No ingresaste ningun dato.")
        return

# Libros = [ (nombre, autor, año) , (nombre, autor, año) , (nombre, autor, año) ]
def verificar_existencia (titulo,libros):


    existe = False
    for libro in libros:
        if libro[0] == titulo:
            print(f"El libro {titulo} ya existe en la biblioteca. ")
            existe = True




def agregar_libro(libros): # Carga de libros,autor,año
    flag = False

    while not flag:
        nombre_libro = input("Ingrese el nombre del libro: ").lower()
        if nombre_libro == "-1":
            print("Datos cargados.")
            flag = True
        else:
            verificar_existencia(nombre_libro,libros)
            comprobar_vacio(nombre_libro)
            autor_libro = input("Ingrese el nombre del autor: ").lower()
            comprobar_vacio(autor_libro)
            año_libro = input("Ingrese el año del libro: ").lower()
            comprobar_vacio (año_libro)
            if año_libro.isnumeric():
                if len(año_libro) == 4:
                    libros.append([nombre_libro,autor_libro,año_libro])
                else:
                    print("El año debe tener 4 digitos.")
            else: 
                print("El año debe ser numerico.")
    
    return libros

def agregar_usuario(usuarios):

    while True:
        nombre_usuario = input("Ingrese el nombre del usuario: ").lower()
        if nombre_usuario == "-1":
            print("Usuarios cargados.")
            return usuarios
        comprobar_vacio(nombre_usuario)
        dni_usuario = input("Ingrese el numero de dni: ").lower()
        comprobar_vacio(dni_usuario)

        #validaciones dni
        dni_valido = True
        if not dni_usuario.isnumeric():
            print("El DNI no es numerico.")
            dni_valido = False

        if len(dni_usuario) != 8:
            print("Tu DNI debe tener 8 digitos.")
            dni_valido = False
        #verificar dni existente
        dni_usuario_existente = False
        for usuario in usuarios:
            if usuario[1] == dni_usuario :
                dni_usuario_existente = True
                print("Este DNI ya fue ingresado.")
        if dni_valido and not dni_usuario_existente:
            usuarios.append([nombre_usuario, dni_usuario])


#lista_de_libros = [ libro[(titulo1, autor, año) , (titulo2, autor, año)] ]
#lista_de_libros[0] = (titulo1, autor, año)
#libro[0] = titulo1

def registrar_prestamo(libros, usuarios, prestamos):
    contador_prestamo= 0
    titulo = input("Ingrese el titulo del libro a prestar: ").lower()

    for libro in libros:
        if libro[0] == titulo:
            dni = input("Ingrese el DNI del usuario: ").lower()
            for usuario in usuarios:
                if usuario[1] == dni:
                    contador_prestamo +=1
                    prestamos.append([titulo,dni,contador_prestamo])
                else:
                    print("El usuario no existe.")
        else:
            print("El libro no existe.")


    return prestamos
def buscar_libro_por_titulo_manual(libros, titulo_buscado):
    titulo_buscado = input("Ingrese el titulo buscado: ").lower()
    for libro in libros:
        if libro[0] == titulo_buscado:
            return (f"el libro que buscas es: {libro[0]} ,el autor es {libro[1]} ,del año {libro[2]} ")
        else:
            return ("El libro buscado no se encuentra en la biblioteca.")


def contar_libros_anteriores_a(libros, año_limite):
    contador = 0
    año = int(input("ingrese el año limite: "))
    for libro in libros:
        if libro[2] < año:
            contador +=1
    return contador

def mostrar_estadisticas (libros,usuarios,prestamos):
    total_libros = len(libros)
    total_usuarios = len(usuarios)
    total_prestamos = len(prestamos)
    libro_mas_prestado = ""
    mas_prestado = 0
    listado_prestamos = prestamos
    for prestamo in prestamos:
        contador = 0
        for i in listado_prestamos:
            if prestamo[0] == i[0]:
                contador +=1
                libro_mas_prestado = prestamo[0]
        if contador > mas_prestado:        
            mas_prestado = contador    
        # ['Cien Años de Soledad', '12345678'],
        # ['1984', '87654321'],
        # ['Don Quijote', '23456789'],
        # ['El Principito', '12345678'],  # libro no existente para mostrar manejo
    
    
    print(f"El total de libros es {total_libros}")
    print(f"El total de usuarios es {total_usuarios}")
    print(f"El total de prestamos es {total_prestamos}")
    print(f"El libro mas prestado es {libro_mas_prestado} con {mas_prestado} prestamos.")








def main():
    libros = []
    usuarios = []
    #MENÚ PRINCIPAL
    print("Bienvenido al Sistema de Biblioteca Digital")
    flag = False
    while not flag:
        opcion = int(input("Seleccione una opcion: \n 1. Agregar Libro \n 2. Agregar Usuario \n 3. Registrar Prestamo \n 4. Buscar Libro \n 0. Salir \n"))
        if opcion == 0:
            print("Gracias por utilizar nuestro servicio digital!. ")
            flag = True
        elif opcion == 1:
            lista_libros= agregar_libro(libros)
            print(lista_libros)
        elif opcion == 2:
            lista_usuario =agregar_usuario(usuarios)
            print(lista_usuario)
        elif opcion == 3:
            lista_prestamos = registrar_prestamo(libros,usuarios,[])
            print(lista_prestamos)
        elif opcion == 4:
            titulo_buscado = buscar_libro_por_titulo_manual(libros, "")
            print(titulo_buscado)
        else:
            print("Opcion invalida, intente nuevamente. ")






main()