from collections import defaultdict

EPSILON = 'ε'
ENDMARKER = '$'


# ----------------------------
# FIRST Computation
# ----------------------------
def compute_first(grammar):
    first = defaultdict(set)

    # Initialize FIRST for terminals
    for nt in grammar:
        for production in grammar[nt]:
            for symbol in production:
                if symbol not in grammar:
                    first[symbol].add(symbol)

    changed = True
    while changed:
        changed = False
        for nt in grammar:
            for production in grammar[nt]:

                # If production is epsilon
                if production == EPSILON:
                    if EPSILON not in first[nt]:
                        first[nt].add(EPSILON)
                        changed = True
                    continue

                for symbol in production:
                    before = len(first[nt])
                    first[nt] |= (first[symbol] - {EPSILON})

                    if EPSILON not in first[symbol]:
                        break
                    else:
                        if symbol == production[-1]:
                            first[nt].add(EPSILON)

                    if len(first[nt]) > before:
                        changed = True

    return first


# ----------------------------
# FOLLOW Computation
# ----------------------------
def compute_follow(grammar, first, start_symbol):
    follow = defaultdict(set)
    follow[start_symbol].add(ENDMARKER)

    changed = True
    while changed:
        changed = False
        for nt in grammar:
            for production in grammar[nt]:
                for i, symbol in enumerate(production):

                    if symbol in grammar:  # Only non-terminals
                        next_symbols = production[i + 1:]

                        if next_symbols:
                            first_next = set()
                            for sym in next_symbols:
                                first_next |= (first[sym] - {EPSILON})
                                if EPSILON not in first[sym]:
                                    break
                            else:
                                first_next.add(EPSILON)

                            before = len(follow[symbol])
                            follow[symbol] |= (first_next - {EPSILON})

                            if EPSILON in first_next:
                                follow[symbol] |= follow[nt]

                            if len(follow[symbol]) > before:
                                changed = True
                        else:
                            before = len(follow[symbol])
                            follow[symbol] |= follow[nt]
                            if len(follow[symbol]) > before:
                                changed = True

    return follow


# ----------------------------
# Print Function
# ----------------------------
def print_sets(title, sets):
    print("\n" + title)
    for nt in sets:
        print(f"{nt} : {{ {', '.join(sets[nt])} }}")


# ----------------------------
# MAIN PROGRAM
# ----------------------------
if __name__ == "__main__":

    # Grammar Format:
    # Each production is a string of symbols
    # Example: E -> E+T | T  written as:
    grammar = {
        'E': ['TR'],
        'R': ['+TR', EPSILON],
        'T': ['FY'],
        'Y': ['*FY', EPSILON],
        'F': ['(E)', 'i']
    }

    start_symbol = 'E'

    print("Grammar:")
    for nt in grammar:
        print(f"{nt} -> {' | '.join(grammar[nt])}")

    first = compute_first(grammar)
    follow = compute_follow(grammar, first, start_symbol)

    print_sets("FIRST Sets", first)
    print_sets("FOLLOW Sets", follow)
