"""Demo no interactivo para `practica2.py`.

Este script carga el código de `practica2.py` sin ejecutar su `main()`
y ejecuta una serie de operaciones con entradas simuladas, mostrando
por pantalla los datos resultantes.

Ejecución (PowerShell):
    python demo_practica2_run.py
"""
from unittest.mock import patch
import re


def load_module_without_main(path):
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    src = re.sub(r'(?m)^\s*main\(\)\s*\n?', '', src)
    ns = {}
    exec(compile(src, path, 'exec'), ns)
    return ns


def run_demo():
    ns = load_module_without_main('c:/Users/rizzo/Desktop/Ayuda Intro Prog/tutoria-6-12-2025/practica2.py')

    agregar_libro = ns['agregar_libro']
    agregar_usuario = ns['agregar_usuario']
    registrar_prestamo = ns['registrar_prestamo']
    buscar = ns['buscar_libro_por_titulo_manual']
    mostrar = ns['mostrar_estadisticas']

    libros = []
    usuarios = []
    prestamos = []

    print('\n--- DEMO: Agregar libros (varios) ---')
    inputs_libro = [
        'Cien Años de Soledad', 'Gabriel García Márquez', '1967',
        'Don Quijote', 'Miguel de Cervantes', '1605',
        '1984', 'George Orwell', '1949',
        'El Aleph', 'Jorge Luis Borges', '1949',
        '-1'
    ]
    with patch('builtins.input', side_effect=inputs_libro):
        agregar_libro(libros)
    # Mostrar libros después de la carga
    print('Libros:')
    for l in libros:
        print(f'  - {l[0]} (Autor: {l[1]}, Año: {l[2]})')

    print('\n--- DEMO: Agregar usuarios (varios) ---')
    inputs_usuario = [
        'Juan Perez', '12345678',
        'Maria Gomez', '87654321',
        'Carlos Lopez', '23456789',
        '-1'
    ]
    with patch('builtins.input', side_effect=inputs_usuario):
        agregar_usuario(usuarios)
    print('Usuarios:')
    for u in usuarios:
        print(f'  - {u[0]} (DNI: {u[1]})')

    print('\n--- DEMO: Registrar préstamos (varios) ---')
    prestamos_inputs = [
        ['Cien Años de Soledad', '12345678'],
        ['Cien Años de Soledad', '87654321'],  # Mismo libro, otro usuario (María Gómez)
        ['Don Quijote', '23456789'],
        ['Don Quijote', '12345678'],  # Don Quijote segunda vez (Juan Perez)
        ['1984', '87654321'],
        ['El Principito', '12345678'],  # libro no existente para mostrar manejo
    ]
    for p_in in prestamos_inputs:
        with patch('builtins.input', side_effect=p_in):
            registrar_prestamo(libros, usuarios, prestamos)
    print('Préstamos:')
    for p in prestamos:
        print(f'  - Libro: {p[0]}, DNI: {p[1]}, contador: {p[2]}')

    print('\n--- DEMO: Buscar libro por título ---')
    with patch('builtins.input', return_value='1984'):
        info = buscar(libros, '')
    print('Resultado búsqueda:', info)
    # Buscar uno que no existe
    with patch('builtins.input', return_value='El Principito'):
        info2 = buscar(libros, '')
    print('Resultado búsqueda (no existe):', info2)

    print('\n--- DEMO: Mostrar estadísticas ---')
    # `mostrar_estadisticas` imprime directamente; llamamos y dejamos que imprima
    mostrar(libros, usuarios, prestamos)

    print('\n--- ANÁLISIS: Libro más prestado (conteo correcto) ---')
    # Contar cuántas veces aparece cada libro en prestamos
    conteo_libros = {}
    for p in prestamos:
        titulo_prestamo = p[0]
        if titulo_prestamo not in conteo_libros:
            conteo_libros[titulo_prestamo] = 0
        conteo_libros[titulo_prestamo] += 1
    
    if conteo_libros:
        libro_mas_prestado = max(conteo_libros, key=conteo_libros.get)
        cantidad = conteo_libros[libro_mas_prestado]
        print(f'Libro más prestado: "{libro_mas_prestado}" con {cantidad} préstamo(s)')
        print('\nDetalle de todos los libros prestados:')
        for libro, cant in sorted(conteo_libros.items(), key=lambda x: x[1], reverse=True):
            print(f'  - "{libro}": {cant} préstamo(s)')
    else:
        print('No hay préstamos registrados.')


if __name__ == '__main__':
    run_demo()
