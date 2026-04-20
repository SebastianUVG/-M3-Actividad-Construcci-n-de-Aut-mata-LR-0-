"""
Programa principal para demostración de la Función CERRADURA LR(0).

Este programa calcula cerraduras de items LR(0) para las gramáticas
definidas en el problema 1 del ejercicio.
"""

from grammar import Grammar, create_arithmetic_grammar
from lr0_closure import LR0Item, LR0Closure, parse_item_string, create_initial_item


def create_grammar_1():
    """Crea la Gramática 1: S → SS+ | SS* | a"""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['S S +', 'S S *', 'a'])
    return grammar


def create_grammar_2():
    """Crea la Gramatica 2: S -> (S) | eps"""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['( S )', 'eps'])
    return grammar


def create_grammar_3():
    """Crea la Gramática 3: S → L, L → aL | a"""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['L'])
    grammar.add_production_explicit('L', ['a L', 'a'])
    return grammar


def demo_grammar_closure(grammar, grammar_name):
    """
    Demuestra el cálculo de cerraduras para una gramática.

    Args:
        grammar: Objeto Grammar
        grammar_name: Nombre de la gramática
    """
    print("\n\n")
    print("=" * 100)
    print(f" {grammar_name:^98} ")
    print("=" * 100)

    # Muestra gramática
    grammar.extract_terminals()
    grammar.display()

    # Crea el calculador de cerradura
    closure_calc = LR0Closure(grammar)

    # Calcula la cerradura del item inicial
    print("\n1. CERRADURA DEL ITEM INICIAL (I0):")
    print("-" * 100)
    initial_item = create_initial_item(grammar)
    initial_set = {initial_item}
    closure_calc.display_closure_calculation(initial_set)

    # Demuestra otras cerraduras segun la gramatica
    if grammar_name.startswith("GRAMATICA 1"):
        # Para gramática 1: S -> SS+ | SS* | a
        print("\n2. CERRADURA CON ITEM: S -> S · S +")
        print("-" * 100)
        item2 = LR0Item('S', ['S'], ['S', '+'])
        closure_calc.display_closure_calculation({item2})

        print("\n3. CERRADURA CON ITEM: S -> S S · +")
        print("-" * 100)
        item3 = LR0Item('S', ['S', 'S'], ['+'])
        closure_calc.display_closure_calculation({item3})

    elif grammar_name.startswith("GRAMATICA 2"):
        # Para gramática 2: S -> (S) | ε
        print("\n2. CERRADURA CON ITEM: S -> ( · S )")
        print("-" * 100)
        item2 = LR0Item('S', ['('], ['S', ')'])
        closure_calc.display_closure_calculation({item2})

    elif grammar_name.startswith("GRAMATICA 3"):
        # Para gramática 3: S -> L, L -> aL | a
        print("\n2. CERRADURA CON ITEM: S -> · L")
        print("-" * 100)
        item2 = LR0Item('S', [], ['L'])
        closure_calc.display_closure_calculation({item2})

        print("\n3. CERRADURA CON ITEM: L -> a · L")
        print("-" * 100)
        item3 = LR0Item('L', ['a'], ['L'])
        closure_calc.display_closure_calculation({item3})


def demo_arithmetic_grammar():
    """Demuestra con la gramática de expresiones aritméticas."""
    grammar = create_arithmetic_grammar()

    print("\n\n")
    print("=" * 100)
    print(" GRAMATICA ADICIONAL: EXPRESIONES ARITMETICAS (CLASE) ".center(100))
    print("=" * 100)

    grammar.extract_terminals()
    grammar.display()

    closure_calc = LR0Closure(grammar)

    # Item inicial
    print("\n1. CERRADURA DEL ITEM INICIAL (I0):")
    print("-" * 100)
    initial_item = LR0Item('E', [], ['T', "E'"])
    closure_calc.display_closure_calculation({initial_item})

    # Otros items
    print("\n2. CERRADURA CON ITEM: E -> T · E'")
    print("-" * 100)
    item2 = LR0Item('E', ['T'], ["E'"])
    closure_calc.display_closure_calculation({item2})


def interactive_closure():
    """Permite al usuario ingresar items y calcular sus cerraduras."""
    print("\n\n")
    print("=" * 100)
    print(" MODO INTERACTIVO: CALCULO DE CERRADURA DE ITEMS LR(0) ".center(100))
    print("=" * 100)

    print("\nGramaticas disponibles:")
    print("  1. S -> S S + | S S * | a")
    print("  2. S -> ( S ) | eps")
    print("  3. S -> L; L -> a L | a")
    print("  4. E -> T E'; E' -> + T E' | eps; T -> F T'; T' -> * F T' | eps; F -> ( E ) | id")

    choice = input("\nSeleccione una gramática (1-4): ").strip()

    grammars = {
        '1': (create_grammar_1(), "Gramatica 1: S -> SS+ | SS* | a"),
        '2': (create_grammar_2(), "Gramatica 2: S -> (S) | eps"),
        '3': (create_grammar_3(), "Gramatica 3: S -> L; L -> aL | a"),
        '4': (create_arithmetic_grammar(), "Gramatica de Expresiones Aritmeticas"),
    }

    if choice not in grammars:
        print("Opcion invalida.")
        return

    grammar, desc = grammars[choice]
    grammar.extract_terminals()

    print(f"\nGramatica seleccionada: {desc}")
    print("\nFormatos de item soportados:")
    print("  - 'A -> . B C D'   (punto al inicio)")
    print("  - 'A -> a . B C'   (punto en el medio)")
    print("  - 'A -> a b c .'   (punto al final)")

    while True:
        print("\n" + "-" * 100)
        item_str = input("Ingrese un item (o 'salir' para terminar): ").strip()

        if item_str.lower() == 'salir':
            break

        item = parse_item_string(item_str, grammar)
        if item is None:
            print("Error: Formato de item invalido.")
            continue

        closure_calc = LR0Closure(grammar)
        closure_calc.display_closure_calculation({item})


def main():
    """Ejecuta la demostración principal."""
    print("\n")
    print("=" * 100)
    print("CALCULO DE CERRADURA (CLOSURE) PARA ITEMS LR(0)".center(100))
    print("=" * 100)

    # Demuestra con las tres gramaticas del problema 1
    demo_grammar_closure(create_grammar_1(), "GRAMATICA 1: S -> SS+ | SS* | a")
    demo_grammar_closure(create_grammar_2(), "GRAMATICA 2: S -> (S) | eps")
    demo_grammar_closure(create_grammar_3(), "GRAMATICA 3: S -> L; L -> aL | a")

    # Demuestra con la gramatica de expresiones aritmeticas
    demo_arithmetic_grammar()

    # Modo interactivo
    print("\n\n")
    print("=" * 100)
    print("DESEA USAR EL MODO INTERACTIVO?".center(100))
    print("=" * 100)

    interactive = input("\n¿Desea calcular cerraduras adicionales? (s/n): ").strip().lower()
    if interactive == 's':
        interactive_closure()

    print("\n\n")
    print("=" * 100)
    print("FIN DEL PROGRAMA".center(100))
    print("=" * 100 + "\n")


if __name__ == "__main__":
    main()
