from enum import Enum

class Cuadrante(Enum):
    UL = (0,0)
    UR = (0,1)   # u -> UP  , d -> DOWN
    DL = (1,0)   # r -> RIGT, l -> LEFT
    DR = (1,1)


def contar_bloques(imagen: list[list[int]], first=True) -> int:
    contador = 0
    imagen_comprimida = comprimir(imagen) if first else imagen
    
    for i in imagen_comprimida:
        if   type(i) == int : contador += 1
        elif type(i) == list: contador += contar_bloques(i,False)
    
    return contador
    


def comprimir(imagen: list[list[int]], first=True):
    
    if es_comprimible(imagen):
        return [imagen[0][0]] if first else imagen[0][0]
    else:
        cuad_ul = dividir(imagen, Cuadrante.UL)
        cuad_ur = dividir(imagen, Cuadrante.UR)
        cuad_dl = dividir(imagen, Cuadrante.DL)
        cuad_dr = dividir(imagen, Cuadrante.DR)
        
        return [comprimir(cuad_ul, False),comprimir(cuad_ur, False),
                comprimir(cuad_dl, False),comprimir(cuad_dr, False)]


def es_comprimible(imagen: list[list[int]]) -> bool:
    
    N = len(imagen)  # Comprueba si todos los píxeles son iguales 
    mar_o_tierra = imagen[0][0]
    for i in imagen:
        if sum(i) in (0, N) and i[0]==mar_o_tierra: continue
        else: return False
    return True


def dividir(imagen: list[list[int]], c: Cuadrante) -> list[list[int]]:
    
    new_cuad = []
    N = len(imagen)//2
    for i in range(N):
        new_row = []
        for j in range(N):
            i_cuad = i+N*c.value[0]  # Lo que hago aquí es desplazar la coordenada 
            j_cuad = j+N*c.value[1]  # para que recorra el cuadrante deseado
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

imagenes = [
    imagen1, imagen2, imagen3, imagen4,
    [[1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1], # 8x8
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1]],
    
    [[1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,0,1,1,1,1,1], # 8x8 con un 0 suelto 
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1]],
    
    [[1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,0,1],
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1], # 8x8 con un 0 suelto
     [1,1,1,1,1,1,1,1],
     [1,1,1,1,1,1,1,1]],
]

twoXtwo = [ [[i,j],[k,l]] 
           for i in range(2)
           for j in range(2)
           for k in range(2)
           for l in range(2)
           ]

if __name__ == "__main__":
    for imagen in imagenes:
        print(contar_bloques(imagen))
    iguales=0
    desiguales=0
    for imagen in twoXtwo:
        if   contar_bloques(imagen) == 1: iguales    += 1
        elif contar_bloques(imagen) == 4: desiguales += 1
    
    print(f"Hay {iguales} iguales (resultado == 1)\ny {desiguales} desiguales (resultado == 4)\nen total son {iguales+desiguales}")
