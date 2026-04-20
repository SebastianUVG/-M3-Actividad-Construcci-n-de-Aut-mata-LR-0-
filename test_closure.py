"""
Test unitario para la función CERRADURA (Closure) de items LR(0).

Este archivo contiene pruebas para verificar la correcta implementación
de la función CERRADURA.
"""

from grammar import Grammar
from lr0_closure import LR0Item, LR0Closure, parse_item_string


def test_basic_closure():
    """Test básico: cerradura con un non-terminal simple."""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['a'])

    closure_calc = LR0Closure(grammar)
    initial = {LR0Item('S', [], ['a'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber exactamente 1 item (el inicial)
    assert len(result) == 1, f"Expected 1 item, got {len(result)}"
    assert LR0Item('S', [], ['a']) in result
    print("[OK] test_basic_closure PASSED")


def test_closure_with_nonterminal():
    """Test: cerradura con non-terminal que necesita expansión."""
    grammar = Grammar(start_symbol='E')
    grammar.add_production_explicit('E', ['T'])
    grammar.add_production_explicit('T', ['F'])
    grammar.add_production_explicit('F', ['a'])

    closure_calc = LR0Closure(grammar)
    initial = {LR0Item('E', [], ['T'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber 3 items: E -> .T, T -> .F, F -> .a
    assert len(result) == 3, f"Expected 3 items, got {len(result)}"

    expected_items = [
        LR0Item('E', [], ['T']),
        LR0Item('T', [], ['F']),
        LR0Item('F', [], ['a'])
    ]

    for item in expected_items:
        assert item in result, f"Missing item: {item}"

    print("[OK] test_closure_with_nonterminal PASSED")


def test_closure_alternatives():
    """Test: cerradura con producciones alternativas."""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['a', 'b'])

    closure_calc = LR0Closure(grammar)
    initial = {LR0Item('S', [], ['a'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber 1 item (punto al inicio y nada más)
    assert len(result) == 1
    print("[OK] test_closure_alternatives PASSED")


def test_grammar_1_problem():
    """Test: gramática 1 del problema (S -> SS+ | SS* | a)"""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['S S +', 'S S *', 'a'])

    closure_calc = LR0Closure(grammar)

    # Test item inicial
    initial = {LR0Item('S', [], ['S'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber 4 items: S -> .S, y todas las 3 producciones de S
    assert len(result) == 4, f"Expected 4 items for S -> .S, got {len(result)}"
    print("[OK] test_grammar_1_problem PASSED")


def test_grammar_3_problem():
    """Test: gramática 3 del problema (S -> L, L -> aL | a)"""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['L'])
    grammar.add_production_explicit('L', ['a L', 'a'])

    closure_calc = LR0Closure(grammar)

    # Test item inicial
    initial = {LR0Item('S', [], ['L'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber: S -> .L, L -> .a L, L -> .a
    assert len(result) == 3, f"Expected 3 items, got {len(result)}"
    assert LR0Item('S', [], ['L']) in result
    assert LR0Item('L', [], ['a', 'L']) in result
    assert LR0Item('L', [], ['a']) in result
    print("[OK] test_grammar_3_problem PASSED")


def test_reduce_item():
    """Test: ítem de reducción (punto al final)."""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['a'])

    closure_calc = LR0Closure(grammar)

    # Ítem con punto al final
    item = LR0Item('S', ['a'], [])
    result, history = closure_calc.calculate_closure({item})

    # Debe haber solo el ítem inicial
    assert len(result) == 1
    assert item in result
    assert len(history) == 0  # No se agregaron items
    print("[OK] test_reduce_item PASSED")


def test_parse_item():
    """Test: parseo de string de item."""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['a B c'])
    grammar.add_production_explicit('B', ['b'])

    # Test diferentes formatos
    item1 = parse_item_string("S -> . a B c", grammar)
    assert item1 is not None
    assert item1.non_terminal == 'S'
    assert item1.before_dot == []
    assert item1.after_dot == ['a', 'B', 'c']

    item2 = parse_item_string("S -> a . B c", grammar)
    assert item2 is not None
    assert item2.before_dot == ['a']
    assert item2.after_dot == ['B', 'c']

    item3 = parse_item_string("S -> a B c .", grammar)
    assert item3 is not None
    assert item3.before_dot == ['a', 'B', 'c']
    assert item3.after_dot == []

    print("[OK] test_parse_item PASSED")


def test_epsilon_production():
    """Test: producciones con epsilon."""
    grammar = Grammar(start_symbol='S')
    grammar.add_production_explicit('S', ['A', 'eps'])
    grammar.add_production_explicit('A', ['a'])

    closure_calc = LR0Closure(grammar)

    initial = {LR0Item('S', [], ['A'])}
    result, history = closure_calc.calculate_closure(initial)

    # Debe haber: S -> .A, A -> .a
    assert len(result) == 2
    assert LR0Item('S', [], ['A']) in result
    assert LR0Item('A', [], ['a']) in result
    print("[OK] test_epsilon_production PASSED")


def run_all_tests():
    """Ejecuta todas las pruebas."""
    print("\n" + "="*60)
    print("EJECUTANDO PRUEBAS DE CERRADURA LR(0)")
    print("="*60 + "\n")

    tests = [
        test_basic_closure,
        test_closure_with_nonterminal,
        test_closure_alternatives,
        test_grammar_1_problem,
        test_grammar_3_problem,
        test_reduce_item,
        test_parse_item,
        test_epsilon_production,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"[FAIL] {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"[ERROR] {test.__name__} ERROR: {e}")
            failed += 1

    print("\n" + "="*60)
    print(f"RESULTADOS: {passed} pasaron, {failed} fallaron")
    print("="*60 + "\n")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
