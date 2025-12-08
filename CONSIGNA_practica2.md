**Consigna — Sistema de Biblioteca Digital**

**Descripción:**
- **Objetivo:** Desarrollar un programa en Python que simule un Sistema de Biblioteca Digital usando únicamente técnicas básicas de programación.
- **Restricción clave:** Todas las búsquedas y comparaciones deben realizarse de forma manual (recorriendo listas y cadenas carácter por carácter cuando sea necesario). No usar funciones avanzadas de búsqueda o bibliotecas externas para la lógica principal.
****
---

**Modelo de datos**
- **`libros`**: lista de libros; cada libro es una sublista con el formato: `[titulo, autor, año]`.
- **`usuarios`**: lista de usuarios; cada usuario es una sublista: `[nombre, dni]`.
- **`prestamos`**: lista de préstamos; cada préstamo es una sublista: `[dni_usuario, titulo_libro]`.

---

**Funciones a implementar**
Se debe implementar, como mínimo, las siguientes funciones con los comportamientos descritos:

- **`agregar_libro(libros)`**: Solicita datos del libro (título, autor, año) y los agrega a la lista `libros`. Debe validar que no exista ya un libro con el mismo título (comparación manual). 

- **`agregar_usuario(usuarios)`**: Solicita nombre y DNI y registra un nuevo usuario en `usuarios`. Validar duplicados por DNI (comparación manual).

- **`registrar_prestamo(libros, usuarios, prestamos)`**: Registra un préstamo sólo si:
  - el usuario (por DNI) existe en `usuarios`,
  - el libro (por título) existe en `libros`,
  - y el mismo préstamo no está ya registrado en `prestamos`.
  Usar comparaciones manuales para verificar existencia. #carga

- **`buscar_libro_por_titulo_manual(libros, titulo_buscado)`**: Busca y devuelve el libro cuyo título coincida con `titulo_buscado` usando recorrido manual de cadenas (comparación carácter por carácter). Debe manejar mayúsculas/minúsculas según se indique (puede sugerirse normalizar manualmente si corresponde).

- **`contar_libros_anteriores_a(libros, año_limite)`**: Devuelve la cantidad de libros cuyo año sea menor que `año_limite`.

- **`mostrar_estadisticas(libros, usuarios, prestamos)`**: Muestra estadísticas básicas del sistema, por ejemplo: total de libros, total de usuarios, total de préstamos, libro más prestado (si se desea), etc.

---

**Requisitos y restricciones de implementación**
- Realizar todas las búsquedas y comparaciones recorriendo explícitamente listas y/o cadenas: por ejemplo, para comparar dos títulos, comparar cada carácter en orden.
- No usar métodos como `str.find()`, `in` para búsqueda de títulos/usuarios en el núcleo de la lógica (se puede usar para I/O o validación secundaria si se justifica, pero la solución debe mostrar la implementación manual).
- Mantener la interfaz de las funciones clara y con parámetros explícitos (no usar variables globales para sustituir parámetros esperados).
- Manejar entradas inválidas de forma amigable (p. ej., año no numérico, DNI repetido, título vacío).

---

**Interfaz — Menú obligatorio**
- Implementar un menú de consola que permita seleccionar y ejecutar las acciones principales: `Agregar libro`, `Agregar usuario`, `Registrar préstamo`, `Buscar libro por título`, `Contar libros anteriores a un año`, `Mostrar estadísticas` y `Salir`.
- El menú debe ejecutarse en un bucle hasta que el usuario elija salir.
- Cada opción debe invocar la función correspondiente y pasar explícitamente las listas `libros`, `usuarios` y `prestamos`.
- Validar la opción ingresada y manejar entradas inválidas sin interrumpir el programa (pedir reintento o volver al menú).
- Mostrar mensajes claros de éxito/error tras cada operación.
- Implementar el menú en el bloque `if __name__ == "__main__":` o en una función `main()` que coordine la ejecución.

---

---

**Sugerencias de diseño y estilo**
- Estructurar el programa con funciones pequeñas y claras (una responsabilidad por función).
- Documentar cada función con docstrings breves que indiquen parámetros y retorno.
- Agregar mensajes al usuario para guiar la interacción (menú simple si se desea una interfaz por consola).

---

**Casos de prueba recomendados**
- Agregar varios libros con títulos que difieran sólo en mayúsculas/minúsculas y comprobar la política de coincidencia.
- Registrar usuarios con DNIs distintos y luego intentar registrar el mismo DNI nuevamente.
- Intentar registrar préstamos cuando el usuario o el libro no existen.
- Contar libros anteriores a un año dado con años límite en los bordes (por ejemplo, libro con año igual al límite).

---

**Criterios de evaluación (sugeridos)**
- **Correctitud:** Funciones cumplen especificaciones y validan condiciones necesarias.
- **Adherencia a la restricción:** Búsquedas y comparaciones hechas manualmente.
- **Robustez:** Manejo de entradas inválidas y casos borde.
- **Código y estilo:** Uso de funciones, docstrings claros y estructura legible.

---

**Ejemplo mínimo de uso**
1. El programa arranca y muestra un menú: agregar libro, agregar usuario, registrar préstamo, buscar libro, contar libros, mostrar estadísticas, salir.
2. El usuario elige `agregar_libro`, ingresa: "Cien Años de Soledad", "Gabriel García Márquez", 1967.
3. Se agrega el libro comprobando que no exista por título.
4. Se registra un préstamo entre un usuario existente y el libro.

