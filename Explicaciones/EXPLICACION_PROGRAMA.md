## ESTRUCTURA COMPLETA DEL REPOSITORIO

### Archivos del Proyecto

```
.
├── Actividad_Practica-Paso1_SLR.pdf       ← Enunciado de la practica
├── README.md                               ← Documentacion principal
├── RESUMEN_CERRADURA.md                   ← Resumen de implementacion
├── 
├── MODULOS PRINCIPALES:
├── grammar.py                              ← Definicion de gramaticas
├── first_follow.py                         ← Calculo de FIRST y FOLLOW
├── parsing_table.py                        ← Tabla de analisis LL(1)
├── 
├── PROBLEMA 2 (NUEVO):
├── lr0_closure.py                          ← Funcion CERRADURA [NUEVO]
├── lr0_main.py                             ← Demostracion CERRADURA [NUEVO]
├── test_closure.py                         ← Tests de CERRADURA [NUEVO]
├──
├── SCRIPTS PRINCIPALES:
├── main.py                                 ← Demostracion FIRST/FOLLOW/LL(1)
├──
└── DOCUMENTACION:
    └── explicacion/
        ├── explicacion.md                  ← Explicacion de algoritmos
        └── explicacion_tabla.md            ← Explicacion de tabla LL(1)
```

---

## DESCRIPCION DE CADA ARCHIVO

### 1. grammar.py (Modulo Fundamental)

**Que hace?**
- Define la clase Grammar para representar gramaticas libres de contexto
- Maneja producciones, terminales y no-terminales

**Clases principales:**
```python
Grammar()
  - add_production_explicit(non_terminal, production_list)
  - extract_terminals()
  - get_all_symbols(production)
  - display()
```

**Funciones de utilidad:**
- create_arithmetic_grammar() - Crea gramatica de expresiones aritmeticas
- create_statements_grammar() - Crea gramatica de expresiones booleanas
- create_functions_grammar() - Crea gramatica de listas de numeros

---

### 2. first_follow.py (Analisis Sintactico - Parte 1)

**Que hace?**
- Calcula conjuntos FIRST de no-terminales
- Calcula conjuntos FOLLOW de no-terminales
- Usa algoritmo iterativo hasta convergencia

**Clase principal:**
```python
FirstFollowAnalyzer(grammar)
  - calculate_first()      → Retorna FIRST sets
  - calculate_follow()     → Retorna FOLLOW sets
  - display_first_follow() → Muestra resultados
```

**Cuando se usa?**
Base para construir tablas de analisis LL(1)

---

### 3. parsing_table.py (Analisis Sintactico - Parte 2)

**Que hace?**
- Construye tabla de analisis predictivo LL(1)
- Detecta conflictos en la tabla
- Analiza si una gramatica es LL(1) o no

**Clase principal:**
```python
ParsingTable(grammar, first_follow_analyzer)
  - build_table()           → Construye tabla
  - display_table()         → Muestra tabla en forma legible
  - display_ll1_analysis()  → Indica si es LL(1) o NO
```

---

### 4. main.py (Programa de Demostracion - Problemas Anteriores)

**Que hace?**
- Demuestra FIRST, FOLLOW y tabla LL(1) para 3 gramaticas
- Analiza si cada gramatica es LL(1)
- Muestra resultados en formato legible

**Gramaticas que prueba:**
1. Expresiones Aritmeticas (LL(1) SI)
2. Expresiones Booleanas (LL(1) SI)
3. Listas de Numeros (LL(1) SI)

**Como ejecutar:**
```bash
python main.py
```

**Que ve?**
- Definicion de gramatica
- Conjuntos FIRST
- Conjuntos FOLLOW
- Tabla de analisis
- Analisis LL(1) (conflictos si los hay)

---

### 5. lr0_closure.py (NUEVO - Funcion CERRADURA)

**Que hace?**
- Define clase LR0Item para representar items LR(0)
- Implementa algoritmo CERRADURA (Closure)
- Proporciona funciones auxiliares (parsing, inicializacion)

**Clases principales:**
```python
LR0Item(non_terminal, before_dot, after_dot)
  - get_next_symbol()    → Simbolo despues del punto
  - is_reduce_item()     → Es item de reduccion?
  - __str__()            → Representacion A -> alpha.beta

LR0Closure(grammar)
  - calculate_closure(initial_items) → Retorna (closure_set, history)
  - display_closure_calculation()    → Muestra proceso paso a paso
```

**Funciones auxiliares:**
```python
parse_item_string(item_str, grammar)  → Convierte string a LR0Item
create_initial_item(grammar)          → Crea S -> .S
```

---

### 6. lr0_main.py (NUEVO - Programa de Demostracion CERRADURA)

**Que hace?**
- Demuestra la funcion CERRADURA con 4 gramaticas diferentes
- Ofrece modo automatico y modo interactivo
- Muestra historico de agregaciones paso a paso

**Dos modos de ejecucion:**

**MODO AUTOMATICO** (sin entrada del usuario):
```bash
python lr0_main.py << 'EOF'
n
EOF
```
- Prueba automaticamente las 4 gramaticas
- Muestra cerradura del item inicial
- Prueba items con punto en diferentes posiciones
- Termina sin modo interactivo

**MODO INTERACTIVO** (con entrada del usuario):
```bash
python lr0_main.py
```
Luego responder "s" a la pregunta de modo interactivo
- Seleccionar una de 4 gramaticas
- Ingresar items manualmente en formato "A -> . B C"
- Ver cerradura completa
- Repetir con otros items

---

### 7. test_closure.py (NUEVO - Pruebas Unitarias)

**Que hace?**
- Contiene 8 pruebas unitarias de la funcion CERRADURA
- Verifica correctness del algoritmo
- Prueba casos especiales y gramaticas reales

**Tests incluidos:**
1. Cerradura basica
2. Expansion de non-terminales
3. Producciones alternativas
4. Gramatica 1 del Problema 1
5. Gramatica 3 del Problema 1
6. Items de reduccion
7. Parsing de strings
8. Producciones epsilon

**Como ejecutar:**
```bash
python test_closure.py
```

**Que ve?**
- Resultado de cada test
- Total de tests pasados/fallados
- Si todos pasan: EXITO [OK]

---

## COMO FUNCIONA EL PROGRAMA

### FLUJO GENERAL DEL PROYECTO

```
Entrada: Gramatica
    |
[PASO 1] grammar.py
    |- Parse de gramatica
    |- Identifica terminales y no-terminales
    +- Almacena producciones
    |
[PASO 2] first_follow.py
    |- Calcula FIRST sets
    |- Calcula FOLLOW sets
    +- Necesario para analisis posterior
    |
[PASO 3A] parsing_table.py (ACTIVIDAD ANTERIOR)
    |- Construye tabla LL(1)
    |- Detecta conflictos
    +- Determina si es LL(1) o NO
    |
[PASO 3B] lr0_closure.py (NUEVA - PROBLEMA 2)
    |- Recibe items LR(0)
    |- Expande non-terminales
    |- Calcula cerradura completa
    +- Retorna conjunto final
    |
Salida: Resultados del analisis
```

---

## QUE DEBERIA OBSERVAR AL EJECUTAR

### Opcion 1: Ver todo (FIRST, FOLLOW, LL(1))

```bash
python main.py
```

**OBSERVARAS:**

Para cada una de las 3 gramaticas:

**a) Definicion de Gramatica:**
```
E -> T E'
E' -> + T E' | eps
T -> F T'
...
```

**b) Conjuntos FIRST:**
```
FIRST(E)  = {id, (}
FIRST(E') = {+, eps}
FIRST(T)  = {id, (}
...
```

**c) Conjuntos FOLLOW:**
```
FOLLOW(E)  = {), $}
FOLLOW(E') = {), $}
FOLLOW(T)  = {), +, $}
...
```

**d) Tabla de Analisis:**
Muestra tabla con no-terminales en filas y terminales en columnas

**e) Analisis LL(1):**
```
[SI] Esta gramatica ES LL(1)
     Sin conflictos en la tabla de analisis.
```

---

### Opcion 2: Ver CERRADURA (PROBLEMA 2)

#### 2a) Modo Automatico (Sin entrada)

```bash
python lr0_main.py << 'EOF'
n
EOF
```

**OBSERVARAS:**

Para cada gramatica (4 gramaticas):

**GRAMATICA 1:** S -> SS+ | SS* | a

**Item 1: Cerradura del item inicial**
```
ITEMS INICIALES:
  1. S -> . S

PROCESO DE CERRADURA:
  Iteracion 1: Agregando S -> . S S +
  Iteracion 1: Agregando S -> . S S *
  Iteracion 1: Agregando S -> . a

CONJUNTO FINAL DE CERRADURA:
  1. S -> . S
  2. S -> . S S *
  3. S -> . S S +
  4. S -> . a

Total de items en la cerradura: 4
```

**Item 2: Item con punto en el medio**
```
ITEMS INICIALES:
  1. S -> S . S +

PROCESO DE CERRADURA:
  Iteracion 1: Agregando S -> . S S +
  Iteracion 1: Agregando S -> . S S *
  Iteracion 1: Agregando S -> . a

CONJUNTO FINAL DE CERRADURA:
  1. S -> . S S *
  2. S -> . S S +
  3. S -> . a
  4. S -> S . S +

Total de items en la cerradura: 4
```

**Item 3: Item de reduccion (punto al final)**
```
ITEMS INICIALES:
  1. S -> S S . +

PROCESO DE CERRADURA:
  Ningun item fue agregado

CONJUNTO FINAL DE CERRADURA:
  1. S -> S S . +

Total de items en la cerradura: 1
```

---

#### 2b) Modo Interactivo (Con entrada)

```bash
python lr0_main.py
```

Cuando pregunte responda "s" para modo interactivo:

```
Gramaticas disponibles:
  1. S -> S S + | S S * | a
  2. S -> ( S ) | eps
  3. S -> L; L -> a L | a
  4. E -> T E' (expresiones aritmeticas)

Seleccione una gramatica (1-4):
```

Ingrese "1" (Gramatica 1)

```
Ingrese un item (o 'salir' para terminar):
```

Ingrese: "L -> a . L"

El programa mostrara:
```
CALCULO DE CERRADURA LR(0)

ITEMS INICIALES:
  1. L -> a . L

PROCESO DE CERRADURA:
  Iteracion 1: Agregando L -> . a L
  Iteracion 1: Agregando L -> . a

CONJUNTO FINAL DE CERRADURA:
  1. L -> . a
  2. L -> . a L
  3. L -> a . L

Total de items en la cerradura: 3
```

---

### Opcion 3: Ejecutar Pruebas

```bash
python test_closure.py
```

**OBSERVARAS:**
```
============================================================
EJECUTANDO PRUEBAS DE CERRADURA LR(0)
============================================================

[OK] test_basic_closure PASSED
[OK] test_closure_with_nonterminal PASSED
[OK] test_closure_alternatives PASSED
[OK] test_grammar_1_problem PASSED
[OK] test_grammar_3_problem PASSED
[OK] test_reduce_item PASSED
[OK] test_parse_item PASSED
[OK] test_epsilon_production PASSED

============================================================
RESULTADOS: 8 pasaron, 0 fallaron
============================================================
```

---

## PUNTOS CLAVE A OBSERVAR

### Cuando ejecute lr0_main.py:

1. **Items Iniciales**
   - El primer item es el que ingreso o se uso

2. **Proceso de Cerradura**
   - Muestra cada item AGREGADO
   - Numero de iteracion
   - Por que se agrego (porque hay un non-terminal despues del punto)

3. **Conjunto Final**
   - Todos los items (iniciales + agregados)
   - Contiene todos los posibles items que se pueden derivar

4. **Total de Items**
   - Numero final de items en la cerradura
   - Indica la "expansion" necesaria

### Observaciones importantes:

- **Item con punto al final:** NO agrega mas items
  ```
  S -> a b c . 
  → Cerradura = {ese item unicamente}
  ```

- **Item con punto antes de non-terminal:** Expande bastante
  ```
  S -> . L
  → Agrega todas las producciones de L
  ```

- **Iteraciones multiples:** Ocurren cuando hay cadenas de derivaciones
  ```
  E -> . T    (Iteracion 1: agrega T -> . F)
  T -> . F    (Iteracion 2: agrega F -> . a)
  ```

---

## RESUMEN DE EJECUCION RECOMENDADA

**Para entender TODO el proyecto en orden:**

```bash
# 1. Ver analisis FIRST, FOLLOW y LL(1)
python main.py

# 2. Ver funcion CERRADURA automaticamente
python lr0_main.py << 'EOF'
n
EOF

# 3. Experimentar interactivamente
python lr0_main.py

# 4. Verificar que todo funciona
python test_closure.py
```

---

## QUE REPRESENTA CADA PARTE

| Archivo | Actividad | Estado |
|---------|-----------|--------|
| main.py | Anterior (LL(1)) | Ya existia |
| grammar.py | Anterior | Ya existia |
| first_follow.py | Anterior | Ya existia |
| parsing_table.py | Anterior | Ya existia |
| lr0_closure.py | Problema 2 (NUEVO) | RECIEN CREADO |
| lr0_main.py | Problema 2 (NUEVO) | RECIEN CREADO |
| test_closure.py | Problema 2 (NUEVO) | RECIEN CREADO |

---

Hay algo especifico que quieras que ejecutemos o expliquemos en mas detalle?
