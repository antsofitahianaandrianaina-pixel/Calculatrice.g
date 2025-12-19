def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b

# Exemple d'utilisation
if __name__ == "__main__":
    print(addition(10, 5))
    print(soustraction(10, 5))
    print(multiplication(10, 5))
    print(division(10, 5))
