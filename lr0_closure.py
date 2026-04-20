"""
Implementacion de la Funcion CERRADURA (Closure) para items LR(0).

Un item LR(0) tiene la forma: A -> alpha.beta
donde:
- A es un no-terminal
- alpha es una secuencia de simbolos (antes del punto)
- beta es una secuencia de simbolos (despues del punto)
- El punto (.) marca la posicion actual

Algoritmo CERRADURA:
Si A -> alpha.Bbeta esta en el conjunto (donde B es un no-terminal):
    Entonces agregue todos los items B -> .gamma para cada produccion B -> gamma
Repita hasta que no se agreguen mas items
"""


class LR0Item:
    """Representa un item LR(0): A -> α·β"""

    def __init__(self, non_terminal, before_dot, after_dot):
        """
        Inicializa un item LR(0).

        Args:
            non_terminal: El no-terminal del lado izquierdo (A)
            before_dot: Symbols antes del punto (α) - lista de símbolos
            after_dot: Symbols después del punto (β) - lista de símbolos
        """
        self.non_terminal = non_terminal
        self.before_dot = before_dot  # Lista de símbolos
        self.after_dot = after_dot    # Lista de símbolos

    def __str__(self):
        """Retorna la representacion en string del item."""
        before = ' '.join(self.before_dot) if self.before_dot else ''
        after = ' '.join(self.after_dot) if self.after_dot else ''

        item_str = f"{self.non_terminal} ->"
        if before:
            item_str += f" {before}"
        item_str += " ."
        if after:
            item_str += f" {after}"

        return item_str

    def __repr__(self):
        return str(self)

    def __hash__(self):
        """Permite usar items en sets."""
        return hash((self.non_terminal, tuple(self.before_dot), tuple(self.after_dot)))

    def __eq__(self, other):
        """Compara dos items por igualdad."""
        if not isinstance(other, LR0Item):
            return False
        return (self.non_terminal == other.non_terminal and
                self.before_dot == other.before_dot and
                self.after_dot == other.after_dot)

    def get_next_symbol(self):
        """Retorna el símbolo inmediatamente después del punto, o None si no hay."""
        if self.after_dot:
            return self.after_dot[0]
        return None

    def is_reduce_item(self):
        """Retorna True si este es un item de reducción (punto al final)."""
        return len(self.after_dot) == 0


class LR0Closure:
    """Calcula la cerradura de un conjunto de items LR(0)."""

    def __init__(self, grammar):
        """
        Inicializa el calculador de cerradura.

        Args:
            grammar: Objeto Grammar con las producciones
        """
        self.grammar = grammar
        self.epsilon = 'eps'

    def calculate_closure(self, initial_items):
        """
        Calcula la cerradura de un conjunto de items.

        Args:
            initial_items: Conjunto de items iniciales (set de LR0Item)

        Returns:
            Tupla (closure_set, history) donde:
            - closure_set: conjunto final de items
            - history: lista de items agregados en cada iteración
        """
        closure_set = set(initial_items)
        history = []  # Lista de (iteración, item_agregado)
        iteration = 0

        changed = True
        while changed:
            changed = False
            iteration += 1
            items_to_check = list(closure_set)

            for item in items_to_check:
                next_symbol = item.get_next_symbol()

                # Si el símbolo siguiente es un no-terminal
                if next_symbol and next_symbol in self.grammar.non_terminals:
                    # Para cada producción de ese no-terminal
                    for production in self.grammar.productions.get(next_symbol, []):
                        # Convierte la producción a una lista de símbolos
                        symbols = self.grammar.get_all_symbols(production)

                        # Crea nuevo item: next_symbol -> · symbols
                        new_item = LR0Item(next_symbol, [], symbols)

                        # Si el item no está ya en la cerradura, lo agrega
                        if new_item not in closure_set:
                            closure_set.add(new_item)
                            history.append((iteration, new_item))
                            changed = True

        return closure_set, history

    def display_closure_calculation(self, initial_items):
        """
        Calcula y muestra detalladamente el proceso de cerradura.

        Args:
            initial_items: Conjunto de items iniciales (set de LR0Item)
        """
        print("\n" + "=" * 80)
        print("CALCULO DE CERRADURA LR(0)")
        print("=" * 80)

        # Muestra items iniciales
        print("\nITEMS INICIALES:")
        print("-" * 80)
        for i, item in enumerate(initial_items, 1):
            print(f"  {i}. {item}")

        # Calcula cerradura
        closure_set, history = self.calculate_closure(initial_items)

        # Muestra proceso
        if history:
            print("\nPROCESO DE CERRADURA:")
            print("-" * 80)
            for iteration, item in history:
                print(f"  Iteración {iteration}: Agregando {item}")
        else:
            print("\nPROCESO DE CERRADURA:")
            print("-" * 80)
            print("  Ningún item fue agregado (la cerradura coincide con el conjunto inicial)")

        # Muestra conjunto final
        print("\nCONJUNTO FINAL DE CERRADURA:")
        print("-" * 80)
        sorted_items = sorted([str(item) for item in closure_set])
        for i, item_str in enumerate(sorted_items, 1):
            print(f"  {i}. {item_str}")

        print("\n" + "=" * 80)
        print(f"Total de items en la cerradura: {len(closure_set)}")
        print("=" * 80 + "\n")


def parse_item_string(item_str, grammar):
    """
    Convierte una representacion en string de un item LR(0) a un objeto LR0Item.

    Formatos soportados:
    - "A -> . B C D"
    - "A -> a b . C D"
    - "A -> a b c ."

    Args:
        item_str: String que representa el item
        grammar: Objeto Grammar

    Returns:
        Objeto LR0Item o None si hay error
    """
    try:
        # Divide en el " -> "
        if " -> " not in item_str:
            return None

        non_terminal, rest = item_str.split(" -> ", 1)
        non_terminal = non_terminal.strip()

        # Verifica que el no-terminal exista
        if non_terminal not in grammar.non_terminals:
            return None

        # Divide en el punto
        if " ." not in rest and "." not in rest:
            return None

        # Busca el punto
        if " ." in rest:
            before_str, after_str = rest.split(" .", 1)
        else:
            before_str, after_str = rest.split(".", 1)

        before_dot = before_str.strip().split() if before_str.strip() else []
        after_dot = after_str.strip().split() if after_str.strip() else []

        return LR0Item(non_terminal, before_dot, after_dot)

    except Exception as e:
        print(f"Error al parsear item: {e}")
        return None


def create_initial_item(grammar):
    """
    Crea el item inicial para construir el autómata LR(0).
    El item inicial es: S' -> · S (donde S' es un nuevo símbolo inicial)

    Nota: Para simplificar, usaremos el mismo símbolo inicial.

    Args:
        grammar: Objeto Grammar

    Returns:
        LR0Item del item inicial
    """
    start_symbol = grammar.start_symbol
    return LR0Item(start_symbol, [], [start_symbol])
