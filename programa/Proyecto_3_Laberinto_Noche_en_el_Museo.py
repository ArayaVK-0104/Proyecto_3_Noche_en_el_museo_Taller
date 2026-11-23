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

