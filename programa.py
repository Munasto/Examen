from fn_file import *
system("cls")
peliculas= {
    "P1990": ["Terminator 2", "genretest1", "timetest", "ratingtest", "langtest", True ],
    "P2001": ["Star Wars: La Venganza de los Sith", "genretest1", "timetest", "ratingtest", "langtest", True ],
    "P0403": ["Crepúsculo", "genretest2", "timetest", "ratingtest", "langtest", True ] 
}
cartelera = {
    "P1990": [1, 10],
    "P2001": [3, 14],
    "P0403": [2, 8]
}
print(cartelera["P1990"][0])
while(True):
    print("""
    ========== MENÚ PRINCIPAL ==========
    1. Cupos por género
    2. Búsqueda de películas por rango de precio
    3. Actualizar precio de película
    4. Agregar película
    5. Eliminar película
    6. Salir
    ====================================
    """)
    opc = leer_opcion()
    match(opc):
        case 1:
            total = 0
            print("Ingrese género de película")
            genre = input(">> ").lower()
            cupos_genero(genre,peliculas,cartelera)
        case 2:
            while(True):
                try:
                    print("ingrese precio Mínimo")
                    minim = int(input(">> "))
                    print("Ingrese precio Máximo")
                    maxim = int(input(">> "))
                    break
                except:
                    print("ERROR: ambos deben ser números enteros")
            busqueda_precio(minim,maxim,cartelera,peliculas)
        
        case 3:
            print("escriba Código de película:")
            code = input(">> ")
            print(code)
            buscar_codigo(code,cartelera)
            print("ingrese Nuevo Precio")
            nprecio = int(input(">> "))
            if actualizar_precio(code,nprecio,cartelera):
                print("Precio Actualizado!")
            
            else:
                print("ERROR: el código no existe")

        case 4:
            print()
        case 5: 
            print()
        case 6:
            print("Programa Finalizado")
            break
        case _:
            print("Elija entre una de las opciones dadas")