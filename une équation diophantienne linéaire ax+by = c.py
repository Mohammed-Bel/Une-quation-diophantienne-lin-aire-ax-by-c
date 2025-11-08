# TP : Équations diophantiennes linéaires
# Programme complet pour résoudre ax + by = c

# 1️⃣ Calcul du PGCD avec l'algorithme d'Euclide
def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# 2️⃣ Algorithme d'Euclide étendu pour trouver (d, x0, y0) tels que ax0 + by0 = d
def euclide_etendu(a, b):
    if b == 0:
        return (a, 1, 0)
    else:
        d, x1, y1 = euclide_etendu(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        return (d, x, y)

# 3️⃣ Vérification de l'existence de solutions entières
def existe_solution(a, b, c):
    d = pgcd(a, b)
    if c % d != 0:
        print("Pas de solution entière")
        return False, d
    else:
        print("Il existe des solutions entières")
        return True, d

# 4️⃣ Calcul d'une solution particulière
def solution_particuliere(a, b, c):
    d, x0, y0 = euclide_etendu(a, b)
    if c % d != 0:
        return None
    xp = x0 * (c // d)
    yp = y0 * (c // d)
    return (xp, yp, d)

# 5️⃣ Forme générale des solutions
def forme_generale(a, b, xp, yp, d):
    alpha = b // d
    beta = -a // d
    print("\nToutes les solutions sont de la forme :")
    print(f"x = {xp} + {alpha}*k")
    print(f"y = {yp} + {beta}*k")
    print("k ∈ Z")

# 6️⃣ Programme principal avec interaction utilisateur
def main():
    print("Résolution de l'équation diophantienne ax + by = c")
    a = int(input("Entrez a: "))
    b = int(input("Entrez b: "))
    c = int(input("Entrez c: "))
    
    ok, d = existe_solution(a, b, c)
    if not ok:
        return
    
    xp, yp, d = solution_particuliere(a, b, c)
    print(f"\nSolution particulière : x = {xp}, y = {yp}, d = {d}")
    
    forme_generale(a, b, xp, yp, d)

if __name__ == "__main__":
    main()
