import random

# la fonction piece renvoie une liste contenant des 0 et des 1, considérez un 1 comme un succès, i.e. une fois ou la pièce tombe sur pile, et 0 comme un échec

def piece(l):
    return [random.randint(0, 1) for i in range(l)]

def proba(n,l,iter=10000):
    # votre programme ici
    success = 0
    for i in range(iter):
        # perform experiment
        results = piece(l)

        # check if experiment gives us n heads
        if sum(results) == n: 
            success += 1

    return success / iter

print(proba(12, 30, 1000000))