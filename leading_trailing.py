from collections import defaultdict

class LeadingTrailing:
    def __init__(self, grammar):
        self.grammar = grammar
        self.leading = defaultdict(set)
        self.trailing = defaultdict(set)

    # 🔹 Compute LEADING
    def compute_leading(self):
        changed = True

        while changed:
            changed = False

            for lhs in self.grammar:
                for production in self.grammar[lhs]:

                    # Case 1: First symbol is terminal
                    if production[0].islower() or not production[0].isalpha():
                        if production[0] not in self.leading[lhs]:
                            self.leading[lhs].add(production[0])
                            changed = True

                    # Case 2: First symbol is non-terminal
                    else:
                        before = len(self.leading[lhs])
                        self.leading[lhs].update(self.leading[production[0]])
                        if len(self.leading[lhs]) > before:
                            changed = True

                    # Case 3: A → B a ...
                    if len(production) > 1:
                        if production[0].isupper() and (
                            production[1].islower() or not production[1].isalpha()
                        ):
                            if production[1] not in self.leading[lhs]:
                                self.leading[lhs].add(production[1])
                                changed = True

    # 🔹 Compute TRAILING
    def compute_trailing(self):
        changed = True

        while changed:
            changed = False

            for lhs in self.grammar:
                for production in self.grammar[lhs]:

                    # Case 1: Last symbol is terminal
                    if production[-1].islower() or not production[-1].isalpha():
                        if production[-1] not in self.trailing[lhs]:
                            self.trailing[lhs].add(production[-1])
                            changed = True

                    # Case 2: Last symbol is non-terminal
                    else:
                        before = len(self.trailing[lhs])
                        self.trailing[lhs].update(self.trailing[production[-1]])
                        if len(self.trailing[lhs]) > before:
                            changed = True

                    # Case 3: A → ... a B
                    if len(production) > 1:
                        if production[-1].isupper() and (
                            production[-2].islower() or not production[-2].isalpha()
                        ):
                            if production[-2] not in self.trailing[lhs]:
                                self.trailing[lhs].add(production[-2])
                                changed = True

    def display(self):
        print("\n🔹 LEADING sets:")
        for nt in self.grammar:
            print(f"LEADING({nt}) = {self.leading[nt]}")

        print("\n🔹 TRAILING sets:")
        for nt in self.grammar:
            print(f"TRAILING({nt}) = {self.trailing[nt]}")


# 🔹 MAIN
if __name__ == "__main__":
    grammar = {
        "E": ["E+T", "T"],
        "T": ["T*F", "F"],
        "F": ["(E)", "i"]
    }

    # Convert productions into list of symbols
    for key in grammar:
        grammar[key] = [list(prod) for prod in grammar[key]]

    lt = LeadingTrailing(grammar)
    lt.compute_leading()
    lt.compute_trailing()
    lt.display()