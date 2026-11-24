#PROYECTO PROGRAMADO #3 - NOCHE EN EL MUSEO
#Kristian Araya Valverde
# ---------------------

#CLASE LABERINTO: Se responsabiliza de guardar, cargar y validar las matrices desde sus archivos.
class Laberinto: 
    #Método Constructor
    #E: Recibe un archivo
    #S: Inicializa los valores en su forma base 
    #R: --------------
    def __init__(self, archivo):
        self.archivo= archivo
        self.matriz= []
        self.nombre_nivel= ""
        self.limite_movimientos= 0
        self.total_piezas= 0

    #E: Analiza la información en el parámetro archivo
    #S: Actualiza los valores de los atributos del objeto Laberinto según el archivo cargado
    #R: Solo analiza un archivo a la vez
    def cargar_nivel(self):
        with open(self.archivo, "r") as archivo:
            linea= archivo.readline()
            datos_nivel= linea.strip().split(";")
            self.nombre_nivel= datos_nivel[0]
            self.limite_movimientos= int(datos_nivel[1])
            for linea in archivo:
                linea= linea.strip()
                fila= []
                for char in linea : 
                    if char == "*":
                        self.total_piezas= self.total_piezas + 1
                    fila= fila + [char]
                self.matriz= self.matriz + [fila]

    #E: Va a recibir la matriz que estamos procesando
    #S: Aplica varias validaciones para comprobar un juego correcto
    #R: La matriz no puede estar vacia, debe de ser rectangular, sus bordes deben de ser #, 
    def validar_matriz(self):
        jugador_encontrado= 0
        if self.matriz == [] or self.matriz[0] == []:
            return "ERROR: Esta matriz esta vacía."
        else:
            for i in range(len(self.matriz)):
                if len(self.matriz[i]) != len(self.matriz[0]):
                    return "ERROR: La matriz que ingreso no es rectangular."
                if self.matriz[i][0] != "#":
                    return "ERROR: El borde izquierdo de la matriz no esta cerrado."
                if self.matriz[i][-1] != "#":
                    return "ERROR: El borde derecho de la matriz no esta cerrado."
            for j in range(len(self.matriz[0])):
                if self.matriz[0][j] != "#":
                    return "ERROR: El borde superior de la matriz no esta cerrado"
                if self.matriz[-1][j] != "#":
                    return "ERROR: El borde inferior de la matriz no esta cerrado"
                                                   

    #E: Recibe la fila y columna que queremos consultar
    #S: Retorna el símbolo de la casilla que consultemos, si es inválida no retorna nada
    #R: La casilla consultada debe de existir dentro de los limites de la matriz y sus coordenadas ser números enteros
    def obtener_casilla(self, fila, columna):
        if isinstance(fila, int) and isinstance(columna, int):
            if fila >= 0 and fila < len(self.matriz):
                if columna >= 0 and columna < len(self.matriz[fila]):
                    return self.matriz[fila][columna]
                else:
                    return None
            else:
                return None
        else:
            return None 