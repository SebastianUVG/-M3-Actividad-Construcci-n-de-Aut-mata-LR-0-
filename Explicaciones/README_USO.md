## 📘 GUÍA DE USO: Función CERRADURA LR(0)

### Cómo Usar el Programa

---

## 🚀 Ejecución Rápida

### **Opción 1: Demostración Automática**
```bash
python lr0_main.py << 'EOF'
n
EOF
```

**¿Qué hace?**
- Demuestra automáticamente las 4 gramáticas
- Muestra cerraduras del item inicial
- Prueba items con punto en diferentes posiciones
- **Sin entrada del usuario**

---

### **Opción 2: Modo Interactivo (Recomendado)**
```bash
python lr0_main.py
```

Luego responde las preguntas:
1. Pregunta sobre demostración automática → `n` (para saltar a interactivo)
2. O después de demostración automática: `s` (para modo interactivo)

---

## 🎮 Modo Interactivo Paso a Paso

### **Paso 1: Seleccionar Gramática**

Se te mostrará:
```
Gramaticas disponibles:
  1. S -> S S + | S S * | a
  2. S -> ( S ) | eps
  3. S -> L; L -> a L | a
  4. E -> T E'; E' -> + T E' | eps; T -> F T'; T' -> * F T' | eps; F -> ( E ) | id

Seleccione una gramatica (1-4):
```

**Escribe:** `1`, `2`, `3` o `4`

---

### **Paso 2: Ingresar Items**

Verás:
```
Formatos de item soportados:
  - 'A -> . B C D'   (punto al inicio)
  - 'A -> a . B C'   (punto en el medio)
  - 'A -> a b c .'   (punto al final)

Ingrese un item (o 'salir' para terminar):
```

Ingresa un item válido o escribe `salir` para terminar.

---

## 📝 Items Válidos por Gramática

---

### **GRAMÁTICA 1: S -> SS+ | SS* | a**

#### Items válidos:

| Posición | Format | Ejemplo | Resultado |
|----------|--------|---------|-----------|
| **Inicio** | punto antes de todo | `S -> . S` | 4 items |
| **Inicio (terminal)** | punto antes de terminal | `S -> . a` | 1 item |
| **Medio** | punto entre símbolos | `S -> S . S +` | 4 items |
| **Medio** | punto entre símbolos | `S -> S . S *` | 4 items |
| **Final** | punto al final | `S -> S S . +` | 1 item |
| **Final** | punto al final | `S -> S S . *` | 1 item |
| **Final** | punto al final | `S -> S . +` | ERROR (S no tiene producción "S +") |

#### Ejemplos de ejecución:

**Ejemplo 1:**
```
Ingrese un item (o 'salir' para terminar):
S -> . S

RESULTADO:
ITEMS INICIALES:
  1. S -> . S

PROCESO DE CERRADURA:
  Iteración 1: Agregando S -> . S S +
  Iteración 1: Agregando S -> . S S *
  Iteración 1: Agregando S -> . a

CONJUNTO FINAL DE CERRADURA:
  1. S -> . S
  2. S -> . S S *
  3. S -> . S S +
  4. S -> . a

Total de items en la cerradura: 4
```

**Ejemplo 2:**
```
Ingrese un item (o 'salir' para terminar):
S -> S S . +

RESULTADO:
ITEMS INICIALES:
  1. S -> S S . +

PROCESO DE CERRADURA:
  Ningún item fue agregado

CONJUNTO FINAL DE CERRADURA:
  1. S -> S S . +

Total de items en la cerradura: 1
```

---

### **GRAMÁTICA 2: S -> (S) | eps**

#### Items válidos:

| Ejemplo | Descripción |
|---------|-------------|
| `S -> . ( S )` | Punto al inicio, antes de ( |
| `S -> ( . S )` | Punto en medio, después de ( |
| `S -> ( S . )` | Punto en medio, después de S |
| `S -> ( S ) .` | Punto al final |
| `S -> . eps` | Punto al inicio, producción epsilon |
| `S -> eps .` | Punto al final, producción epsilon |

#### Ejemplos de ejecución:

**Ejemplo 1: Punto antes de non-terminal S**
```
Ingrese un item (o 'salir' para terminar):
S -> ( . S )

RESULTADO:
ITEMS INICIALES:
  1. S -> ( . S )

PROCESO DE CERRADURA:
  Iteración 1: Agregando S -> . ( S )
  Iteración 1: Agregando S -> . eps

CONJUNTO FINAL DE CERRADURA:
  1. S -> ( . S )
  2. S -> . ( S )
  3. S -> . eps

Total de items en la cerradura: 3
```

**Ejemplo 2: Item de reducción**
```
Ingrese un item (o 'salir' para terminar):
S -> ( S ) .

RESULTADO:
Ningún item fue agregado
Total de items en la cerradura: 1
```

---

### **GRAMÁTICA 3: S -> L; L -> aL | a**

#### Items válidos:

| Ejemplo | Descripción |
|---------|-------------|
| `S -> . L` | Item inicial |
| `S -> L .` | Item de reducción |
| `L -> . a L` | Punto al inicio |
| `L -> . a` | Punto al inicio |
| `L -> a . L` | Punto después de terminal a |
| `L -> a L .` | Punto al final |
| `L -> a . ` | Punto después de a (sin L) |

#### Ejemplos de ejecución:

**Ejemplo 1: Item inicial**
```
Ingrese un item (o 'salir' para terminar):
S -> . L

RESULTADO:
ITEMS INICIALES:
  1. S -> . L

PROCESO DE CERRADURA:
  Iteración 1: Agregando L -> . a L
  Iteración 1: Agregando L -> . a

CONJUNTO FINAL DE CERRADURA:
  1. S -> . L
  2. L -> . a L
  3. L -> . a

Total de items en la cerradura: 3
```

**Ejemplo 2: Cascada de iteraciones**
```
Ingrese un item (o 'salir' para terminar):
L -> a . L

RESULTADO:
ITEMS INICIALES:
  1. L -> a . L

PROCESO DE CERRADURA:
  Iteración 1: Agregando L -> . a L
  Iteración 1: Agregando L -> . a

CONJUNTO FINAL DE CERRADURA:
  1. L -> a . L
  2. L -> . a L
  3. L -> . a

Total de items en la cerradura: 3
```

---

### **GRAMÁTICA 4: E -> TE'; E' -> +TE' | eps; T -> FT'; T' -> *FT' | eps; F -> (E) | id**

#### Items válidos para cada No-terminal:

**E (Producción: T E')**
```
E -> . T E'        (punto inicio)
E -> T . E'        (punto medio)
E -> T E' .        (punto final)
```

**E' (Producciones: + T E' | eps)**
```
E' -> . + T E'     (punto inicio)
E' -> + . T E'     (punto medio)
E' -> + T . E'     (punto medio)
E' -> + T E' .     (punto final)
E' -> . eps        (epsilon inicio)
E' -> eps .        (epsilon final)
```

**T (Producción: F T')**
```
T -> . F T'        (punto inicio)
T -> F . T'        (punto medio)
T -> F T' .        (punto final)
```

**T' (Producciones: * F T' | eps)**
```
T' -> . * F T'     (punto inicio)
T' -> * . F T'     (punto medio)
T' -> * F . T'     (punto medio)
T' -> * F T' .     (punto final)
T' -> . eps        (epsilon inicio)
T' -> eps .        (epsilon final)
```

**F (Producciones: ( E ) | id)**
```
F -> . ( E )       (punto inicio)
F -> ( . E )       (punto medio)
F -> ( E . )       (punto medio)
F -> ( E ) .       (punto final)
F -> . i d         (punto inicio con id)
F -> i . d         (punto medio con id)
F -> i d .         (punto final con id)
```

#### Ejemplos de ejecución:

**Ejemplo 1: Item inicial E -> . T E'**
```
Ingrese un item (o 'salir' para terminar):
E -> . T E'

RESULTADO:
ITEMS INICIALES:
  1. E -> . T E'

PROCESO DE CERRADURA:
  Iteración 1: Agregando T -> . F T'
  Iteración 2: Agregando F -> . ( E )
  Iteración 2: Agregando F -> . i d

CONJUNTO FINAL DE CERRADURA:
  1. E -> . T E'
  2. T -> . F T'
  3. F -> . ( E )
  4. F -> . i d

Total de items en la cerradura: 4
```

**Ejemplo 2: E -> T . E' (expandiendo E')**
```
Ingrese un item (o 'salir' para terminar):
E -> T . E'

RESULTADO:
ITEMS INICIALES:
  1. E -> T . E'

PROCESO DE CERRADURA:
  Iteración 1: Agregando E' -> . + T E'
  Iteración 1: Agregando E' -> . eps

CONJUNTO FINAL DE CERRADURA:
  1. E -> T . E'
  2. E' -> . + T E'
  3. E' -> . eps

Total de items en la cerradura: 3
```

**Ejemplo 3: F -> . i d (terminal)**
```
Ingrese un item (o 'salir' para terminar):
F -> . i d

RESULTADO:
ITEMS INICIALES:
  1. F -> . i d

PROCESO DE CERRADURA:
  Ningún item fue agregado

CONJUNTO FINAL DE CERRADURA:
  1. F -> . i d

Total de items en la cerradura: 1
```

**Ejemplo 4: Expansión con paréntesis**
```
Ingrese un item (o 'salir' para terminar):
F -> . ( E )

RESULTADO:
ITEMS INICIALES:
  1. F -> . ( E )

PROCESO DE CERRADURA:
  Iteración 1: Agregando E -> . T E'
  Iteración 2: Agregando T -> . F T'
  Iteración 3: Agregando F -> . ( E )
  Iteración 3: Agregando F -> . i d

CONJUNTO FINAL DE CERRADURA:
  1. F -> . ( E )
  2. E -> . T E'
  3. T -> . F T'
  4. F -> . ( E )
  5. F -> . i d

Total de items en la cerradura: 5
```

---

## ❌ Errores Comunes y Soluciones

| Error | Causa | Solución |
|-------|-------|----------|
| `Error: Formato de item invalido` | No parece un item válido | Usa formato: `A -> . B C` |
| Item no encontrado | Símbolo después de punto no existe | Verifica que el símbolo esté en la gramática |
| Parsing incorrecto | Espacios faltantes | Separa todos los símbolos con espacios |
| `salir` no funciona | Mayúsculas incorrectas | Escribe en minúsculas: `salir` |

---

## 📊 Comparación de Comportamientos

### Cuando punto está **AL INICIO**
```
S -> . L
↓
Se agregan TODAS las producciones de L
Resultado: Múltiples items
```

### Cuando punto está **EN MEDIO**
```
S -> a . B c
↓
Si B es non-terminal: Se agregan sus producciones
Si B es terminal: No se agrega nada
Resultado: Variable
```

### Cuando punto está **AL FINAL**
```
S -> a b c .
↓
No hay nada que expandir
Resultado: Mismo item (cantidad = 1)
```

---

## 🎯 Consejos de Uso

1. **Comienza con item inicial** de cada gramática:
   - Gramática 1: `S -> . S`
   - Gramática 2: `S -> . ( S )`
   - Gramática 3: `S -> . L`
   - Gramática 4: `E -> . T E'`

2. **Prueba punto en diferentes posiciones** para ver cómo cambia la cerradura

3. **Observa patrones:**
   - Punto antes de non-terminal: Expansión
   - Punto antes de terminal: Sin expansión
   - Punto al final: Sin expansión

4. **Verifica convergencia:** Cuando dice "Ningún item fue agregado", se alcanzó punto fijo

---

## ✅ Checklist de Prueba

- [ ] Probé Gramática 1 con punto al inicio
- [ ] Probé Gramática 1 con punto al final
- [ ] Probé Gramática 2 con item que tiene epsilon
- [ ] Probé Gramática 3 con cascada de iteraciones
- [ ] Probé Gramática 4 con expansión compleja
- [ ] Escribí "salir" para terminar programa

---

**Ver también:** `README.md` para explicación del código
