import unittest
import re
import builtins
from unittest.mock import patch


def load_module_without_main(path):
    """Carga el código de `path` en un namespace evitando ejecutar llamadas a `main()`.
    Devuelve el dict que actúa como namespace del módulo cargado.
    """
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    # Eliminar llamadas a main() solas en una línea para evitar ejecución interactiva
    src = re.sub(r'(?m)^\s*main\(\)\s*\n?', '', src)
    ns = {}
    exec(compile(src, path, 'exec'), ns)
    return ns


class TestPractica2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ns = load_module_without_main('c:/Users/rizzo/Desktop/Ayuda Intro Prog/tutoria-6-12-2025/practica2.py')

    def test_comprobar_vacio_prints(self):
        comprobar_vacio = self.ns['comprobar_vacio']
        with patch('builtins.print') as mock_print:
            comprobar_vacio("")
            mock_print.assert_called_with('No ingresaste ningun dato.')

    def test_verificar_existencia_prints_when_found(self):
        verificar_existencia = self.ns['verificar_existencia']
        libros = [["Libro A", "Autor A", "2000"]]
        with patch('builtins.print') as mock_print:
            verificar_existencia("Libro A", libros)
            mock_print.assert_called_with('El libro Libro A ya existe en la biblioteca. ')

    def test_agregar_libro_appends_and_returns(self):
        agregar_libro = self.ns['agregar_libro']
        libros = []
        inputs = ['Libro A', 'Autor A', '2000', '-1']
        with patch('builtins.input', side_effect=inputs):
            with patch('builtins.print'):
                result = agregar_libro(libros)
        self.assertIn(['Libro A', 'Autor A', '2000'], libros)
        self.assertEqual(result, libros)

    def test_agregar_usuario_appends_and_returns(self):
        agregar_usuario = self.ns['agregar_usuario']
        usuarios = []
        inputs = ['Alice', '12345678', '-1']
        with patch('builtins.input', side_effect=inputs):
            with patch('builtins.print'):
                result = agregar_usuario(usuarios)
        self.assertIn(['Alice', '12345678'], usuarios)

    def test_registrar_prestamo_appends(self):
        registrar_prestamo = self.ns['registrar_prestamo']
        libros = [["Libro A", "Autor A", "2000"]]
        usuarios = [["Alice", "12345678"]]
        prestamos = []
        inputs = ['Libro A', '12345678']
        with patch('builtins.input', side_effect=inputs):
            with patch('builtins.print'):
                result = registrar_prestamo(libros, usuarios, prestamos)
        # Se espera que se agregue un préstamo con contador 1
        self.assertIn(['Libro A', '12345678', 1], result)

    def test_buscar_libro_por_titulo_manual_found(self):
        buscar = self.ns['buscar_libro_por_titulo_manual']
        libros = [["Libro A", "Autor A", "2000"]]
        with patch('builtins.input', return_value='Libro A'):
            info = buscar(libros, '')
        self.assertIn('Libro A', info)
        self.assertIn('Autor A', info)
        self.assertIn('2000', info)

    def test_mostrar_estadisticas_prints_counts(self):
        mostrar = self.ns['mostrar_estadisticas']
        libros = [["L1", "A1", "1999"], ["L2", "A2", "2001"]]
        usuarios = [["U1", "11111111"]]
        prestamos = [["L1", "11111111", 1]]
        with patch('builtins.print') as mock_print:
            mostrar(libros, usuarios, prestamos)
            # Verificar que haya al menos 3 llamadas a print con la información requerida
            calls = [c.args[0] for c in mock_print.call_args_list]
            self.assertIn('El total de libros es 2', calls)
            self.assertIn('El total de usuarios es 1', calls)
            self.assertIn('El total de prestamos es 1', calls)


if __name__ == '__main__':
    unittest.main()
