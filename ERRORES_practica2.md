# Errores encontrados en `practica2.py`

## 1. Función `registrar_prestamo()` — Lógica rota

### Problema:
```python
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
                    print("El usuario no existe.")  # ❌ Se imprime N-1 veces por cada usuario que NO es el correcto
        else:
            print("El libro no existe.")  # ❌ Se imprime N-1 veces por cada libro que NO es el buscado

    return **prestamos**
```

### Errores:
1. **`else` en el segundo `for`**: Imprime "El usuario no existe" por cada usuario que NO coincida con el DNI ingresado. Si hay 3 usuarios y uno no existe, imprime 2 veces.
2. **`else` en el primer `for`**: Imprime "El libro no existe" por cada libro que NO sea el buscado. Genera mensajes duplicados e indeseados.
3. **`contador_prestamo` global**: Usa un contador que se incrementa globalmente. Esto hace que si registras:
   - Préstamo 1: Don Quijote → contador = 1
   - Préstamo 2: 1984 → contador = 2
   - Préstamo 3: Don Quijote (nuevo) → contador = 3
   
   **Resultado**: Don Quijote tiene 2 préstamos (con contadores 1 y 3), pero el sistema reporta que está siendo contado como el "más prestado" con contador=3, cuando debería ser contado por **cuántas veces aparece en la lista de préstamos**, no por su valor de contador.

### Solución correcta:

```python
def registrar_prestamo(libros, usuarios, prestamos):
    titulo = input("Ingrese el titulo del libro a prestar: ")
    
    # Verificar que el libro existe
    libro_existe = False
    for libro in libros:
        if libro[0] == titulo:
            libro_existe = True
            break
    
    if not libro_existe:
        print("El libro no existe.")
        return prestamos
    
    dni = input("Ingrese el DNI del usuario: ")
    
    # Verificar que el usuario existe
    usuario_existe = False
    for usuario in usuarios:
        if usuario[1] == dni:
            usuario_existe = True
            break
    
    if not usuario_existe:
        print("El usuario no existe.")
        return prestamos
    
    # Verificar que el préstamo no esté ya registrado
    prestamo_existe = False
    for prestamo in prestamos:
        if prestamo[0] == titulo and prestamo[1] == dni:
            prestamo_existe = True
            print("Este préstamo ya está registrado.")
            break
    
    if not prestamo_existe:
        prestamos.append([titulo, dni])  # Sin contador, o contar al final
        print(f"Préstamo registrado: {titulo} → {dni}")
    
    return prestamos
```

---

## 2. Función `buscar_libro_por_titulo_manual()` — Retorna última iteración

### Problema:
```python
def buscar_libro_por_titulo_manual(libros, titulo_buscado):
    titulo_buscado = input("Ingrese el titulo buscado: ").lower()
    for libro in libros:
        if libro[0] == titulo_buscado:
            info =(f"el libro que buscas es: {libro[0]} ,el autor es {libro[1]} ,del año {libro[2]} ")
        else:
            info = ("El libro buscado no se encuentra en la biblioteca.")
    return info
```

### Error:
- Si el libro NO está en la lista, `info` se asigna en **cada iteración** donde no coincide, retornando el mensaje de "no encontrado" siempre.
- Si la lista tiene 3 libros y el buscado no existe, la variable `info` se asigna 3 veces con el mensaje de "no encontrado".

### Solución correcta:

```python
def buscar_libro_por_titulo_manual(libros, titulo_buscado):
    titulo_buscado = input("Ingrese el titulo buscado: ")
    for libro in libros:
        if libro[0] == titulo_buscado:
            return f"El libro que buscas es: {libro[0]}, el autor es {libro[1]}, del año {libro[2]}"
    # Si no encontró, retorna al final del bucle
    return "El libro buscado no se encuentra en la biblioteca."
```

---

## 3. Función `contar_libros_anteriores_a()` — Acceso a índice inválido

### Problema:
```python
def contar_libros_anteriores_a(libros, año_limite):
    contador = 0
    año = int("ingrese el año limite: ")  # ❌ Intenta convertir string literal, no entrada del usuario
    for libro in libros:
        if libro[3] < año:  # ❌ Los libros tienen 3 elementos (índices 0,1,2), no 4
            contador +=1
    return contador
```

### Errores:
1. `int("ingrese el año limite: ")` → Intenta convertir el string literal a int, causará error.
2. `libro[3]` → Acceso a índice 3 cuando un libro solo tiene `[titulo, autor, año]` (índices 0, 1, 2).

### Solución correcta:

```python
def contar_libros_anteriores_a(libros, año_limite):
    contador = 0
    año = int(input("Ingrese el año limite: "))
    for libro in libros:
        if int(libro[2]) < año:  # libro[2] es el año
            contador += 1
    return contador
```

---

## 4. Función `buscar_libro_por_titulo_manual()` — Conversión a minúsculas inconsistente

### Problema:
- Convierte `titulo_buscado` a minúsculas, pero los títulos en `libros` están en su formato original (mezcla de mayúsculas).
- Ejemplo: "Don Quijote" en la lista, pero búsqueda por "don quijote" no coincide.

### Solución:
Normalizar ambos para comparación:
```python
def buscar_libro_por_titulo_manual(libros, titulo_buscado):
    titulo_buscado = input("Ingrese el titulo buscado: ").lower()
    for libro in libros:
        if libro[0].lower() == titulo_buscado:  # Normalizar ambos
            return f"El libro que buscas es: {libro[0]}, el autor es {libro[1]}, del año {libro[2]}"
    return "El libro buscado no se encuentra en la biblioteca."
```

---

## Resumen de correcciones necesarias

| Función | Error | Impacto | Severidad |
|---------|-------|--------|-----------|
| `registrar_prestamo()` | Lógica de bucles rota (múltiples `else`) | Préstamos registrados incorrectamente; mensajes duplicados | 🔴 **CRÍTICA** |
| `buscar_libro_por_titulo_manual()` | Retorna última iteración; sin `return` temprano | Búsquedas no funcionan correctamente | 🔴 **CRÍTICA** |
| `contar_libros_anteriores_a()` | Acceso a índice inválido (libro[3]) | IndexError en tiempo de ejecución | 🔴 **CRÍTICA** |
| `contar_libros_anteriores_a()` | `int("string literal")` | ValueError en tiempo de ejecución | 🔴 **CRÍTICA** |
| `buscar_libro_por_titulo_manual()` | Comparación case-sensitive | Búsquedas fallan por mayúsculas | 🟡 **MEDIA** |

---

## Recomendaciones para los alumnos

Al revisar su código, pueden verificar:
1. **Estructura de bucles**: ¿Están usando `if/else` correctamente? El `else` de un `for` se ejecuta al final del bucle si no hay `break`. El `else` de un `if` debe estar **asociado al `if`**, no al `for`.
2. **Índices de acceso**: Contar cuántos elementos tiene cada sublista y verificar que los índices sean válidos.
3. **Comparación de strings**: Considerar si la comparación debe ser sensible a mayúsculas (case-sensitive) o no.
4. **Entrada del usuario**: Usar `input()` para obtener datos, no strings literales.
