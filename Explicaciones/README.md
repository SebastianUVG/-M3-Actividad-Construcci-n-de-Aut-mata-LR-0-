## Implementación de Función CERRADURA (Closure) para Items LR(0)

### Problema 2 - 50%

**Objetivo:** Implementar un programa que calcule la cerradura (closure) de un conjunto de items LR(0).

---

## 📁 Estructura del Proyecto

```
.
├── grammar.py              → Definición de gramáticas libres de contexto
├── lr0_closure.py          → Implementación de función CERRADURA [PRINCIPAL]
├── lr0_main.py             → Programa principal de demostración
├── test_closure.py         → Pruebas unitarias
├── README.md               → Este archivo (explicación de código)
└── README_USO.md           → Guía de uso del programa
```

---

## 🔧 Descripción de Módulos

### **1. grammar.py** (Dependencia)

**Propósito:** Define la clase `Grammar` para representar gramáticas libres de contexto.

**Clase principal:**
```python
Grammar(start_symbol=None)
  - add_production_explicit(non_terminal, production_list)
  - extract_terminals()
  - get_all_symbols(production)
  - display()
```

**Funciones de utilidad:**
- `create_arithmetic_grammar()` - E -> T E'; E' -> + T E' | eps; T -> F T'; T' -> * F T' | eps; F -> ( E ) | id
- `create_statements_grammar()` - Expresiones booleanas
- `create_functions_grammar()` - Listas de números

---

### **2. lr0_closure.py** (Módulo Principal) ⭐

**Propósito:** Implementa el algoritmo CERRADURA para items LR(0).

#### **Clase LR0Item**
Representa un item LR(0) en forma: `A -> α·β`

```python
LR0Item(non_terminal, before_dot, after_dot)
```

**Atributos:**
- `non_terminal`: No-terminal del lado izquierdo (string)
- `before_dot`: Símbolos antes del punto (lista)
- `after_dot`: Símbolos después del punto (lista)

**Métodos:**
```python
get_next_symbol()      # Retorna primer símbolo después del punto o None
is_reduce_item()       # Retorna True si punto está al final
__str__()              # Representación: "A -> α·β"
__hash__()             # Permite usar en sets
__eq__()               # Comparación por igualdad
```

---

#### **Clase LR0Closure**
Implementa el algoritmo de CERRADURA.

```python
LR0Closure(grammar)
```

**Método principal:**
```python
calculate_closure(initial_items)
    Entrada: Set de LR0Item
    Salida:  (closure_set, history)
             - closure_set: Set final de items
             - history: Lista de items agregados por iteración
```

**Método de visualización:**
```python
display_closure_calculation(initial_items)
    Muestra paso a paso:
    - Items iniciales
    - Items agregados por iteración
    - Conjunto final de cerradura
```

---

#### **Funciones Auxiliares**

```python
parse_item_string(item_str, grammar)
    Convierte string a LR0Item
    Formatos soportados:
    - "A -> . B C D"   (punto al inicio)
    - "A -> a . B C"   (punto en el medio)
    - "A -> a b c ."   (punto al final)

create_initial_item(grammar)
    Crea item inicial: S -> ·S
```

---

### **3. lr0_main.py** (Programa Principal)

**Propósito:** Demuestra la función CERRADURA con 4 gramáticas diferentes.

**Gramáticas incluidas:**
```python
create_grammar_1()      # S -> SS+ | SS* | a
create_grammar_2()      # S -> (S) | eps
create_grammar_3()      # S -> L; L -> aL | a
create_arithmetic_grammar()  # Expresiones aritméticas
```

**Funciones principales:**

```python
demo_grammar_closure(grammar, grammar_name)
    Demuestra cerradura con:
    - Item inicial
    - Items con punto en diferentes posiciones

demo_arithmetic_grammar()
    Demostración especial para gramática de expresiones

interactive_closure()
    Modo interactivo: permite ingresar items manualmente

main()
    Ejecuta demostración automática + opción interactiva
```

---

### **4. test_closure.py** (Pruebas Unitarias)

**Propósito:** Valida la correctness del algoritmo CERRADURA.

**8 Tests incluidos:**
1. `test_basic_closure()` - Cerradura sin expansión
2. `test_closure_with_nonterminal()` - Expansión de non-terminales
3. `test_closure_alternatives()` - Producciones alternativas
4. `test_grammar_1_problem()` - Gramática 1 del Problema 1
5. `test_grammar_3_problem()` - Gramática 3 del Problema 1
6. `test_reduce_item()` - Items de reducción (punto al final)
7. `test_parse_item()` - Parsing de strings de items
8. `test_epsilon_production()` - Producciones con epsilon

**Estado:** ✅ 8/8 PASADAS

---

## 🎯 Algoritmo CERRADURA

### Especificación

```
ENTRADA: Conjunto I de items LR(0)
SALIDA:  CERRADURA(I)

Algoritmo:
  J = I
  while existe item A -> α·Bβ en J donde B es non-terminal:
    for cada producción B -> γ en la gramática:
      agregar item B -> ·γ a J si no está ya presente
  return J
```

### Implementación en `lr0_closure.py`

```python
# Método: calculate_closure()
closure_set = set(initial_items)
changed = True
while changed:
    changed = False
    for item in items a verificar:
        next_symbol = item.get_next_symbol()
        if next_symbol es non-terminal:
            for cada producción de next_symbol:
                nueva_item = LR0Item(next_symbol, [], simbolos)
                if nueva_item no está en closure_set:
                    closure_set.add(nueva_item)
                    changed = True
return closure_set
```

---

## 🔄 Flujo de Ejecución

```
Usuario inicia programa
    ↓
[main.py] Demuestra automáticamente 4 gramáticas
    ├─ Para cada gramática:
    ├─ Calcula cerradura del item inicial
    └─ Calcula cerraduras con punto en diferentes posiciones
    ↓
[Opción interactiva] ¿Calcular más cerraduras?
    ├─ Sí: Modo interactivo
    │   ├─ Seleccionar gramática (1-4)
    │   ├─ Ingresar items manualmente
    │   └─ Ver cerradura paso a paso
    └─ No: Terminar
```

---

## 📊 Gramáticas Disponibles

### **Gramática 1:** S -> SS+ | SS* | a
- No-terminales: {S}
- Terminales: {S, +, *, a}
- Uso: Expresiones con operadores + y *

### **Gramática 2:** S -> (S) | eps
- No-terminales: {S}
- Terminales: {(, ), eps}
- Uso: Paréntesis anidados

### **Gramática 3:** S -> L; L -> aL | a
- No-terminales: {S, L}
- Terminales: {a}
- Uso: Cadenas de 'a's

### **Gramática 4:** E -> TE'; E' -> +TE' | eps; T -> FT'; T' -> *FT' | eps; F -> (E) | id
- No-terminales: {E, E', T, T', F}
- Terminales: {+, *, (, ), id}
- Uso: Expresiones aritméticas

---

## 🧪 Pruebas Unitarias

Ejecutar:
```bash
python test_closure.py
```

Resultado esperado:
```
[OK] test_basic_closure PASSED
[OK] test_closure_with_nonterminal PASSED
[OK] test_closure_alternatives PASSED
[OK] test_grammar_1_problem PASSED
[OK] test_grammar_3_problem PASSED
[OK] test_reduce_item PASSED
[OK] test_parse_item PASSED
[OK] test_epsilon_production PASSED

RESULTADOS: 8 pasaron, 0 fallaron
```

---

## 📋 Requisitos Cumplidos

- ✅ Función CERRADURA implementada correctamente
- ✅ Toma conjunto de items LR(0) como entrada
- ✅ Retorna conjunto completo con cerradura aplicada
- ✅ Implementa regla: Si A → α·Bβ, agregar B → ·γ
- ✅ Itera hasta que no se agreguen más items (punto fijo)
- ✅ Permite ingresar item o conjunto de items inicial
- ✅ Muestra cerradura completa calculada
- ✅ Muestra items de entrada
- ✅ Muestra cada item agregado durante cálculo
- ✅ Muestra conjunto final
- ✅ Pruebas con gramáticas de Problema 1
- ✅ Pruebas con gramática de clase (expresiones aritméticas)
- ✅ Items con punto en diferentes posiciones
- ✅ NO incluye función GOTO (conforme a requisitos)

---

## 🛠 Dependencias

- Python 3.6+
- Sin dependencias externas

---

## 👤 Autor

Sebastian Garcia (22291) - Diseño de Lenguajes de Programación - Abril 2026

---

**Ver también:** `README_USO.md` para guía de uso del programa
