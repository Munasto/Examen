from os import system

def leer_opcion():
    while(True):
        print("Ingrese Opción:")
        try:
            opc = int(input(">> "))
            return opc
        except:
            print("ERROR:Ingrese solamente un Número Entero")
        
def cupos_genero(genero,dicc1,dicc2):
    total = 0
    for i in dicc1:
        if genero == (dicc1[i][1]):
            total += (dicc2[i][1])
    print(total)

def busqueda_precio(p_min,p_max,dicc1,dicc2):
    peliprecio = []
    for i in dicc1:
        if p_min < (dicc1[i][0]) < p_max and (dicc1[i][1]) > 0:
            encontrapeli = f"{dicc2[i][0]}--{i}"
            peliprecio.append(encontrapeli)
    for i in peliprecio:
        print(f"{i}\n")
def buscar_codigo(codigo,dicc1):
    haycodigo = False
    for i in dicc1:
        i = f"{i}"
        if i == codigo:
            haycodigo = True
    if haycodigo:
        return True
    else:
        return False
def actualizar_precio(codigo,nuevo_precio,dicc1):
    if buscar_codigo(codigo,dicc1):
        (dicc1[codigo]).pop(0)
        (dicc1[codigo]).insert(0,nuevo_precio)
        return True
    else:
        return False

