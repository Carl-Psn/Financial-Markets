# Fin Markets Fast Solver (Tout en decimal) - Mock 9


def q1():
    print("\n--- Q1 : Futures Cloture Avant T ---")
    sens = input("Sens (L=Long / S=Short) : ").upper()
    q = float(input("Quantite Q (ex: 92) : "))
    f0 = float(input("Prix initial F0 (ex: 50) : "))
    f_today = float(input("Prix cloture F (ex: 61) : "))

    if sens == "L":
        gain_today = q * (f_today - f0)
    else:
        gain_today = q * (f0 - f_today)

    print("----------------------")
    print("Gain aujourd'hui :", int(round(gain_today, 0)))
    print("Cashflow en T = 0")


def q2():
    print("\n--- Q2 : Cashflow Short Futures ---")
    q = float(input("Quantite Q (ex: 44) : "))
    f0 = float(input("Prix Futures F0 (ex: 12) : "))
    st = float(input("Prix Spot ST (ex: 50) : "))

    cf = q * (f0 - st)

    print("----------------------")
    print("Cashflow T =", int(round(cf, 0)))


def q3():
    print("\n--- Q3 : Cashflow Long Futures ---")
    q = float(input("Quantite Q (ex: 87) : "))
    f0 = float(input("Prix Futures F0 (ex: 22) : "))
    st = float(input("Prix Spot ST (ex: 71) : "))

    cf = q * (st - f0)

    print("----------------------")
    print("Cashflow T =", int(round(cf, 0)))


def q4():
    print("\n--- Q4 : Taux Forward f(t1->t2) ---")
    t1 = float(input("Date t1 (ex: 3) : "))
    f1 = float(input("Prix F_t1 (ex: 704) : "))
    t2 = float(input("Date t2 (ex: 4) : "))
    f2 = float(input("Prix F_t2 (ex: 730) : "))

    f_rate = (f2 / f1) ** (1 / (t2 - t1)) - 1

    print("----------------------")
    print("f =", round(f_rate, 4))


def q5():
    print("\n--- Q5 : Fwd Oblig (Mois) ---")
    c = float(input("Coupon annuel C (ex: 10) : "))
    n = float(input("Nominal N (ex: 110) : "))
    t_bond = int(input("Mat Oblig (ans, ex: 2) : "))
    r = float(input("Taux plat r (ex: 0.05) : "))
    mois = float(input("Mat Fwd (mois, ex: 17) : "))

    t_fwd = mois / 12.0
    # Prix spot S0 de l'obligation
    s0 = sum([c / ((1 + r) ** t) for t in range(1, t_bond + 1)]) + (
        n / ((1 + r) ** t_bond)
    )
    # Soustraction automatique des coupons verses avant t_fwd
    pv_cpns = sum(
        [c / ((1 + r) ** t) for t in range(1, t_bond + 1) if t <= t_fwd]
    )

    f0 = (s0 - pv_cpns) * ((1 + r) ** t_fwd)

    print("----------------------")
    print("S0 =", round(s0, 2))
    print("F0 =", round(f0, 2))


def main():
    while True:
        print("\n=== FIN SOLVER (MOCK 9) ===")
        print("1: Futures Cloture (CF=0)")
        print("2: Cashflow Short Futures")
        print("3: Cashflow Long Futures")
        print("4: Taux Forward (F_t1, F_t2)")
        print("5: Fwd Oblig (en mois)")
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