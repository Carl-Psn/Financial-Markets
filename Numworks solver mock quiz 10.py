# Fin Markets Fast Solver (Options & Forwards) - Mock 10


def q1():
    print("\n--- Q1 : Payoff Long Option ---")
    typ = input("Type (C=Call / P=Put) : ").upper()
    k = float(input("Strike K : "))
    st = float(input("Spot ST : "))

    payoff = max(st - k, 0) if typ == "C" else max(k - st, 0)

    print("----------------------")
    print("Payoff =", round(payoff, 2))


def q2():
    print("\n--- Q2 : Payoff Short Option ---")
    typ = input("Type (C=Call / P=Put) : ").upper()
    k = float(input("Strike K : "))
    st = float(input("Spot ST : "))

    payoff = -max(st - k, 0) if typ == "C" else -max(k - st, 0)

    print("----------------------")
    print("Payoff =", round(payoff, 2))


def q3():
    print("\n--- Q3 : Fwd + Call + Put ---")
    s_fwd = input("Sens Fwd (L/S, ex: S) : ").upper()
    f0 = float(input("Prix Fwd F0 (ex: 55) : "))
    s_call = input("Sens Call (L/S, ex: L) : ").upper()
    kc = float(input("Strike Call (ex: 25) : "))
    s_put = input("Sens Put (L/S, ex: S) : ").upper()
    kp = float(input("Strike Put (ex: 25) : "))
    st = float(input("Spot ST (ex: 21) : "))

    cf_fwd = (st - f0) if s_fwd == "L" else (f0 - st)
    cf_call = max(st - kc, 0) if s_call == "L" else -max(st - kc, 0)
    cf_put = max(kp - st, 0) if s_put == "L" else -max(kp - st, 0)

    total = cf_fwd + cf_call + cf_put

    print("----------------------")
    print("Net CF =", round(total, 2))


def q4():
    print("\n--- Q4 : Portefeuille 2 Options ---")
    n1 = float(input("Qte Opt1 (+Long/-Short, ex: 4) : "))
    t1 = input("Type Opt1 (C/P, ex: P) : ").upper()
    k1 = float(input("Strike K1 (ex: 10) : "))
    n2 = float(input("Qte Opt2 (+Long/-Short, ex: -2) : "))
    t2 = input("Type Opt2 (C/P, ex: C) : ").upper()
    k2 = float(input("Strike K2 (ex: 30) : "))
    st = float(input("Spot ST (ex: 24) : "))

    v1 = max(st - k1, 0) if t1 == "C" else max(k1 - st, 0)
    v2 = max(st - k2, 0) if t2 == "C" else max(k2 - st, 0)
    cf = (n1 * v1) + (n2 * v2)

    print("----------------------")
    print("Cashflow =", round(cf, 2))


def q5():
    print("\n--- Q5 : ST du Payoff Max ---")
    n1 = float(input("Qte Opt1 (+Long/-Short, ex: 1) : "))
    t1 = input("Type Opt1 (C/P, ex: P) : ").upper()
    k1 = float(input("Strike K1 (ex: 146) : "))
    n2 = float(input("Qte Opt2 (+Long/-Short, ex: -2) : "))
    t2 = input("Type Opt2 (C/P, ex: P) : ").upper()
    k2 = float(input("Strike K2 (ex: 22) : "))

    candidats = [0.0, k1, k2, max(k1, k2) + 1000.0]
    best_st = 0.0
    max_payoff = -1e18

    for st in candidats:
        v1 = max(st - k1, 0) if t1 == "C" else max(k1 - st, 0)
        v2 = max(st - k2, 0) if t2 == "C" else max(k2 - st, 0)
        p = (n1 * v1) + (n2 * v2)
        if p > max_payoff:
            max_payoff = p
            best_st = st

    print("----------------------")
    if best_st > max(k1, k2):
        print("Payoff infini (ST -> +inf)")
    else:
        print("ST max =", round(best_st, 2))
        print("Payoff max =", round(max_payoff, 2))


def main():
    while True:
        print("\n=== FIN SOLVER (MOCK 10) ===")
        print("1: Payoff Long Option")
        print("2: Payoff Short Option")
        print("3: Fwd + Call + Put")
        print("4: Portefeuille 2 Options")
        print("5: ST du Payoff Max")
        print("0: Quitter")

        choix = input("Q# (0-5) : ")
        if choix == "1":
            q1()
        elif choix == "2":
            q2()
        elif choix == "3":
            q3()
        elif choix == "4":
            q4()
        elif choix == "5":
            q5()
        elif choix == "0":
            break


main()
