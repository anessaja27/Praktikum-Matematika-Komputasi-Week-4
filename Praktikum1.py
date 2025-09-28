def proporsitional_logic():
        print("====================================\n")
        print("=== Proporsitional Logic ===")
        p = True
        q = False
        print(f"Proposisi p: {p}") # p adalah True
        print(f"Proposisi q: {q}") # q adalah False
        print(f"Not p: {not p}") # Negasi dari p
        print(f"p AND q: {p and q}") # Konjungsi
        print(f"p OR q: {p or q}") # Disjungsi
        print("====================================\n")

def conjunction():
      print("=== Conjuction ===")
      p = False
      q = True
      print(f"p: {p}, q: {q}, p AND q: {p and q}")
      print("====================================\n")

def disjunction():
    print("=== Disjunction ===")
    p = True
    q = True
    print(f"p: {p}, q: {q}, p OR q: {p or q}")
    print("====================================\n")


def implication():
    print("=== Implication ===")
    p = False
    q = False
    print(f"p: {p}, q: {q}, p -> q: {not p or q}")
    print("====================================\n")


def biconditional():
    print("=== Biconditional ===")
    p = True
    q = False
    print(f"p: {p}, q: {q}, p <-> q: {(p and q) or (not p and not q)}")
    print("====================================\n")


def exclusive_disjunction():
    print("=== Exclusive Disjunction ===")
    p = True
    q = False
    # Disjungsi Eksklusif (XOR)
    xor_result = p ^ q  # XOR operator
    print(f"p: {p}, q: {q}, p XOR q: {xor_result}")  # Menampilkan hasil XOR
    print("====================================\n")


def combine_propositions():
    print("=== Combine Proposition ===")
    p = True
    q = False
    r = True

    # Menggunakan operator logika
    print(f"p AND (q OR r): {p and (q or r)}")   # Mengkombinasikan AND dan OR
    print(f"(p OR q) AND r: {(p or q) and r}")  # Mengkombinasikan OR dan AND
    print("====================================\n")


def truth_table():
    print("=== Truth Table ===")
    print("p\tq\tp AND q\tp OR q\tNot p\tp -> q\tp <-> q")
    for p in [True, False]:
        for q in [True, False]:

            conjunction = p and q

            disjunction = p or q

            implication = (not p) or q

            biconditional = (p and q) or (not p and not q)

            print(f"{p}\t{q}\t{conjunction}\t\t{disjunction}\t\t{not p}\t{implication}\t{biconditional}")
    print("====================================\n")


if __name__ == "__main__":

    # course_contract()
    proporsitional_logic()

    conjunction()
    disjunction()
    implication()
    biconditional()

    exclusive_disjunction()
    combine_propositions()

    truth_table()
