## Guia de Uso - Calculo de Cerradura LR(0)

---

## Ejecucion del Programa

### Modo automatico (sin entrada):
```bash
python lr0_main.py << 'EOF'
n
EOF
```

Se ejecuta demostracion automatica de las 4 gramaticas y termina.

### Modo interactivo (recomendado):
```bash
python lr0_main.py
```

Luego responde 's' cuando pregunte sobre modo interactivo.

---

## Instrucciones Paso a Paso

### Paso 1: Seleccionar Gramatica

El programa mostrara:
```
Gramaticas disponibles:
  1. S -> S S + | S S * | a
  2. S -> ( S ) | eps
  3. S -> L; L -> a L | a
  4. E -> T E'; E' -> + T E' | eps; T -> F T'; T' -> * F T' | eps; F -> ( E ) | id

Seleccione una gramatica (1-4):
```

Ingresa 1, 2, 3 o 4.

### Paso 2: Ingresar Items

El programa pedira:
```
Ingrese un item (o 'salir' para terminar):
```

Ingresa un item valido o 'salir' para terminar.

### Paso 3: Ver Resultado

El programa mostrara:
```
ITEMS INICIALES:
  1. [tu item]

PROCESO DE CERRADURA:
  [iteraciones donde se agregan items]

CONJUNTO FINAL DE CERRADURA:
  [todos los items incluyendo agregados]

Total de items en la cerradura: [numero]
```

---

## Formatos Validos de Items

Un item valido tiene el formato: A -> antes . despues

Ejemplos:
- A -> . B C        (punto al inicio)
- A -> a . B c      (punto en medio)
- A -> a b c .      (punto al final)

---

## Items Validos por Gramatica

GRAMATICA 1: S -> SS+ | SS* | a

Items validos:
  - S -> . S
  - S -> . a
  - S -> S . S +
  - S -> S . S *
  - S -> S S . +
  - S -> S S . *

Ejemplo de entrada:
  - S -> . S

Resultado esperado:
  ITEMS INICIALES:
    1. S -> . S
  
  PROCESO DE CERRADURA:
    - Iteracion 1: Agregando S -> . S S +
    - Iteracion 1: Agregando S -> . S S *
    - Iteracion 1: Agregando S -> . a
  
  CONJUNTO FINAL DE CERRADURA:
    1. S -> . S
    2. S -> . S S *
    3. S -> . S S +
    4. S -> . a
  
  Total de items en la cerradura: 4

---

GRAMATICA 2: S -> (S) | eps

Items validos:
  - S -> . ( S )
  - S -> ( . S )
  - S -> ( S . )
  - S -> ( S ) .
  - S -> . eps
  - S -> eps .

Ejemplo de entrada:
  - S -> ( . S )

Resultado esperado:
  ITEMS INICIALES:
    1. S -> ( . S )
  
  PROCESO DE CERRADURA:
    - Iteracion 1: Agregando S -> . ( S )
    - Iteracion 1: Agregando S -> . eps
  
  CONJUNTO FINAL DE CERRADURA:
    1. S -> ( . S )
    2. S -> . ( S )
    3. S -> . eps
  
  Total de items en la cerradura: 3

---

GRAMATICA 3: S -> L; L -> aL | a

Items validos:
  - S -> . L
  - S -> L .
  - L -> . a L
  - L -> . a
  - L -> a . L
  - L -> a L .

Ejemplo de entrada:
  - S -> . L

Resultado esperado:
  ITEMS INICIALES:
    1. S -> . L
  
  PROCESO DE CERRADURA:
    - Iteracion 1: Agregando L -> . a L
    - Iteracion 1: Agregando L -> . a
  
  CONJUNTO FINAL DE CERRADURA:
    1. S -> . L
    2. L -> . a L
    3. L -> . a
  
  Total de items en la cerradura: 3

---

GRAMATICA 4: E -> TE'; E' -> +TE' | eps; T -> FT'; T' -> *FT' | eps; F -> (E) | id

Items validos para E:
  - E -> . T E'
  - E -> T . E'
  - E -> T E' .

Items validos para E':
  - E' -> . + T E'
  - E' -> + . T E'
  - E' -> + T . E'
  - E' -> + T E' .
  - E' -> . eps
  - E' -> eps .

Items validos para T:
  - T -> . F T'
  - T -> F . T'
  - T -> F T' .

Items validos para T':
  - T' -> . * F T'
  - T' -> * . F T'
  - T' -> * F . T'
  - T' -> * F T' .
  - T' -> . eps
  - T' -> eps .

Items validos para F:
  - F -> . ( E )
  - F -> ( . E )
  - F -> ( E . )
  - F -> ( E ) .
  - F -> . i d
  - F -> i . d
  - F -> i d .

Ejemplo de entrada:
  - E -> . T E'

Resultado esperado:
  ITEMS INICIALES:
    1. E -> . T E'
  
  PROCESO DE CERRADURA:
    - Iteracion 1: Agregando T -> . F T'
    - Iteracion 2: Agregando F -> . ( E )
    - Iteracion 2: Agregando F -> . i d
  
  CONJUNTO FINAL DE CERRADURA:
    1. E -> . T E'
    2. T -> . F T'
    3. F -> . ( E )
    4. F -> . i d
  
  Total de items en la cerradura: 4

---

## Que Esperar

Cuando el punto esta ANTES de un no-terminal:
  Se agregan TODAS las producciones de ese no-terminal.
  Resultado: Multiples items.

Cuando el punto esta ANTES de un terminal:
  No se agrega nada.
  Resultado: Solo el item original.

Cuando el punto esta AL FINAL:
  No se agrega nada.
  Resultado: Solo el item original.

---

## Errores Comunes

Error: Formato de item invalido
  Causa: El texto no parece un item valido
  Solucion: Usa formato correcto, ej: "S -> . a B"

Error: No-terminal no existe
  Causa: Usaste un no-terminal que no esta en la gramatica
  Solucion: Verifica los no-terminales de la gramatica seleccionada

Error: Falta espacio
  Causa: Los simbolos no estan separados por espacios
  Solucion: Separa cada simbolo con un espacio

---

## Para Terminar

Escribe "salir" cuando el programa pida un item.

---

Autor: Sebastian Garcia - 2026
