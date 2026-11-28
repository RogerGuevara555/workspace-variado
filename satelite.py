from enum import Enum

class Cuadrante(Enum):
    UL = [0,0]
    UR = [0,1]   # u -> UP  , d -> DOWN
    DL = [1,0]   # r -> RIGT, l -> LEFT
    DR = [1,1]


def contar_bloques(imagen: list[list[int]]) -> int:
    
    return len(comprimir(imagen)) 


def comprimir(imagen: list[list[int]]) -> list[list[int]]:
    
    if es_comprimible(imagen):
        return imagen[0][0]
    else:
        cuad_ul = dividir(imagen, Cuadrante.UL)
        cuad_ur = dividir(imagen, Cuadrante.UR)
        cuad_dl = dividir(imagen, Cuadrante.DL)
        cuad_dr = dividir(imagen, Cuadrante.DR)
        
        return [[comprimir(cuad_ul),comprimir(cuad_ur)],
                [comprimir(cuad_dl),comprimir(cuad_dr)]]


def es_comprimible(imagen: list[list[int]]) -> bool:
    
    N = len(imagen)  
    mar_o_tierra: int = imagen[0][0]
    for i in range(N):
        for j in range(N):
            if imagen[i][j] == mar_o_tierra: continue
            else: 
                return False
    return True  # Comprueba si todos los píxeles son iguales 


def dividir(imagen: list[list[int]], c: Cuadrante) -> list[list[int]]:
    
    new_cuad = []
    N = len(imagen)/2
    for i in range(N):
        new_row = []
        for j in range(N):
            i_cuad = i+N*c[0]  # Lo que hago aquí es desplazar la coordenada 
            j_cuad = j+N*c[1]  # para que recorra el cuadrante deseado
            new_row.append(imagen[i_cuad][j_cuad])
        new_cuad.append(new_row)
        
    return new_cuad    



imagen1 = [[1]]
imagen2 = [[0,0],
           [0,0]]
imagen3 = [[1,0],
           [0,1]]
imagen4 = [
    [1,1,0,0],
    [1,1,0,0],
    [0,0,1,0],
    [0,0,0,1]
]

if __name__ == "__main__":
    print(contar_bloques(imagen1))
    print(contar_bloques(imagen2))
    print(contar_bloques(imagen3))
    print(contar_bloques(imagen4))