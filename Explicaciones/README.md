## Implementacion de Funcion CERRADURA para Items LR(0)

Problema 2 - Programa que calcula la cerradura (closure) de un conjunto de items LR(0).

---

## Estructura del Proyecto

```
.
├── README.md              Explicacion del codigo
├── README_USO.md          Guia de uso del programa
├── grammar.py             Definicion de gramaticas
├── lr0_closure.py         Implementacion de CERRADURA
├── lr0_main.py            Programa principal
└── test_closure.py        Pruebas unitarias
```

---

## Descripcion de Modulos

### grammar.py

Define la clase Grammar para representar gramaticas libres de contexto.

Clase principal:
- Grammar(start_symbol)
  - add_production_explicit(non_terminal, production_list)
  - extract_terminals()
  - get_all_symbols(production)
  - display()

Funciones de utilidad:
- create_arithmetic_grammar() - Expresiones aritmeticas
- create_statements_grammar() - Expresiones booleanas
- create_functions_grammar() - Listas de numeros

---

### lr0_closure.py

Implementacion principal del algoritmo CERRADURA.

Clase LR0Item:
Representa un item LR(0) en forma A -> alpha.beta

```python
LR0Item(non_terminal, before_dot, after_dot)

Atributos:
  non_terminal: No-terminal del lado izquierdo
  before_dot: Simbolos antes del punto
  after_dot: Simbolos despues del punto

Metodos:
  get_next_symbol()     Retorna simbolo despues del punto
  is_reduce_item()      True si punto esta al final
  __str__()             Representacion del item
  __hash__()            Permite usar en sets
  __eq__()              Comparacion de items
```

Clase LR0Closure:
Implementa el algoritmo de CERRADURA

```python
LR0Closure(grammar)

Metodos:
  calculate_closure(initial_items)
    Entrada: Set de LR0Item
    Retorna: (closure_set, history)
      closure_set: Conjunto final de items
      history: Items agregados por iteracion
  
  display_closure_calculation(initial_items)
    Muestra proceso paso a paso
```

Funciones auxiliares:
- parse_item_string(item_str, grammar)
  Convierte string a LR0Item
  Soporta formatos: "A -> . B", "A -> a . B", "A -> a ."

- create_initial_item(grammar)
  Crea item inicial S -> .S

---

### lr0_main.py

Programa principal de demostracion.

Grammaticas incluidas:
- Gramatica 1: S -> SS+ | SS* | a
- Gramatica 2: S -> (S) | eps
- Gramatica 3: S -> L; L -> aL | a  
- Gramatica 4: E -> TE'; E' -> +TE' | eps; T -> FT'; T' -> *FT' | eps; F -> (E) | id

Funciones principales:
- demo_grammar_closure(grammar, grammar_name)
  Demuestra cerradura con diferentes items

- demo_arithmetic_grammar()
  Demostracion especial para gramatica 4

- interactive_closure()
  Modo interactivo para ingresar items manualmente

- main()
  Ejecuta demostracion automatica mas opcion interactiva

---

### test_closure.py

Suite de pruebas unitarias para validar el algoritmo.

Tests incluidos:
1. test_basic_closure - Cerradura sin expansion
2. test_closure_with_nonterminal - Expansion de no-terminales
3. test_closure_alternatives - Producciones alternativas
4. test_grammar_1_problem - Gramatica 1
5. test_grammar_3_problem - Gramatica 3
6. test_reduce_item - Items de reduccion
7. test_parse_item - Parsing de strings
8. test_epsilon_production - Producciones con epsilon

Ejecutar:
```bash
python test_closure.py
```

Resultado esperado: 8 pasaron, 0 fallaron

---

## Algoritmo CERRADURA

Especificacion:

ENTRADA: Conjunto I de items LR(0)
SALIDA: CERRADURA(I)

Algoritmo:
  J = I
  while existe item A -> alpha.Bbeta en J donde B es non-terminal:
    for cada produccion B -> gamma en la gramatica:
      agregar item B -> .gamma a J si no esta presente
  return J

Implementacion:
El algoritmo itera sobre los items del conjunto. Para cada item que tiene un
no-terminal despues del punto, agrega todos los items iniciales de ese 
no-terminal. Continua hasta alcanzar punto fijo, es decir, cuando no se
pueden agregar mas items.

---

## Requisitos Cumplidos

- Funcion CERRADURA implementada correctamente
- Toma conjunto de items LR(0) como entrada
- Retorna conjunto completo con cerradura aplicada
- Implementa regla: Si A -> alpha.Bbeta, agregar B -> .gamma
- Itera hasta que no se agreguen mas items
- Permite ingresar item o conjunto de items inicial
- Muestra cerradura completa calculada
- Muestra items de entrada
- Muestra cada item agregado durante calculo
- Muestra conjunto final
- Pruebas con gramaticas de Problema 1
- Pruebas con gramatica de clase
- Items con punto en diferentes posiciones
- NO incluye funcion GOTO

---

## Ejecucion

### Modo automatico:
```bash
python lr0_main.py << 'EOF'
n
EOF
```

### Modo interactivo:
```bash
python lr0_main.py
```

### Ejecutar pruebas:
```bash
python test_closure.py
```

---

## Requisitos

Python 3.6 o superior. Sin dependencias externas.

---

Autor: Sebastian Garcia - Diseno de Lenguajes de Programacion - 2026
