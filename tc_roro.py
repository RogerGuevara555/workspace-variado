
def cadenas_abc(n: int) -> list[str]:

    if n == 0: return [""]
    if n == 1: return ["a", "b", "c"]

    cadena_nueva = []
    for cadena_menor in cadenas_abc(n-1):
        cadena_nueva.append(cadena_menor + "a")
        cadena_nueva.append(cadena_menor + "b")
        cadena_nueva.append(cadena_menor + "c")
    return cadena_nueva

    

print(cadenas_abc(0)) 
print(cadenas_abc(1)) 
print(cadenas_abc(2)) 
print(cadenas_abc(3)) 
#print(cadenas_abc(4)) 
