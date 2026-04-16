import json
import csv
def menuPrincipal():
    print("---------------------------------------")
    print("SISTEMA DE FACRURACION RESTAURANTE ACME")
    print("1. Menu productos")
    print("2. Menu mesas")
    print("3. Menu clientes")
    print("4. Crear factura")
    print("5. Registro de ventas")
    print("6. Ranking menos vendidos")
    print("7. Salir")
    print("---------------------------------------")
    
def menuProductos():
    print("---------------------------------------")
    print("MENU PRODUCTOS")
    print("1. registrar producto")
    print("2. ver productos")
    print("3. Salir")
    print("---------------------------------------")
    
def menuMesas():
    print("---------------------------------------")
    print("MENU MESAS")
    print("1. registrar mesas")
    print("2. ver mesas")
    print("3. Salir")
    print("---------------------------------------")
    
def menuClientes():
    print("---------------------------------------")
    print("MENU CLIENTES")
    print("1. registrar clientes")
    print("2. ver clientes")
    print("3. Salir")
    print("---------------------------------------")

def leerArchivo(ruta):
    try:
        with open(ruta,"r")as file:
            return json.load(file)
    except Exception:
        return []
    
def guardarArchivo(ruta,datos):
    with open(ruta,"w")as file:
        json.dump(datos,file,indent=4)
    

def registrarProductos(listaProductos):
    diccionarioProductos = {
        "codigo":input("digite codigo: "),
        "nombre":input("digite nombre: "),
        "precio":input("digite precio: "),
        "iva":input("digite iva: ")
    }
    listaProductos.append(diccionarioProductos)
    guardarArchivo("productos.json",listaProductos)
    return listaProductos
    
def registrarMesas(listaMesas):
    diccionarioMesas = {
        "codigo":input("digite codigo: "),
        "nombre":input("digite nombre: "),
        "puestos":input("digite puestos: "),
    }
    listaMesas.append(diccionarioMesas)
    guardarArchivo("mesas.json",listaMesas)
    return listaMesas

def generarReporteCSV(facturasFiltradas, listaProductos):
    nombre_archivo = "reporte_ventas.csv"
    encabezados = ["Mesa", "Producto", "Cantidad", "Subtotal", "IVA", "Total"]
    
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(encabezados) 

        for factura in facturasFiltradas:
            mesa = factura["codigoMesa"]
            
            for item in factura["productos"]:
                for p in listaProductos:
                    if p["codigo"] == item["codigo"]:
                        precio = float(p["precio"])
                        iva_porc = float(p["iva"])
                        cant = int(item["cantidad"])
                        
                        subtotal = precio * cant
                        iva_valor = subtotal * iva_porc
                        total = subtotal + iva_valor
                        
                        writer.writerow([mesa, p["nombre"], cant, subtotal, iva_valor, total])
    
    print("---------------------------------------")
    print(f"¡Listo! Archivo '{nombre_archivo}' creado.")
    print("---------------------------------------")

def rankingProductosMenosVendidos(listaFacturas, listaProductos):
    # 1. Creamos la "hoja de conteo"
    conteo_ranking = []

    # 2. Llenamos la hoja usando el código de cada producto
    for p in listaProductos:
        # Guardamos el código como texto para evitar errores de comparación
        diccionario_auxiliar = {
            "codigo": str(p["codigo"]),
            "vendidos": 0
        }
        conteo_ranking.append(diccionario_auxiliar)

    # 3. Revisamos las ventas en las facturas
    for factura in listaFacturas:
        for item in factura["productos"]:
            codigo_vendido = str(item["codigo"]) 
            cantidad_vendida = int(item["cantidad"])
            
            # Buscamos este código en nuestra lista de conteo
            for producto_conteo in conteo_ranking:
                if producto_conteo["codigo"] == codigo_vendido:
                    # Sumamos la cantidad vendida al total de ese código
                    producto_conteo["vendidos"] = producto_conteo["vendidos"] + cantidad_vendida
                    break 

    # 4. Ordenamos de menor a mayor basado en 'vendidos'
    lista_ordenada = sorted(conteo_ranking, key=lambda x: x["vendidos"])

    # 5. Mostramos el resultado usando el CODIGO
    print("\n---------- RANKING: 5 CODIGOS MENOS VENDIDOS ----------")
    contador = 1
    for p in lista_ordenada:
        # Aquí es donde cambiamos para que imprima el código
        print(f"{contador}. Código Producto: {p['codigo']} | Unidades Vendidas: {p['vendidos']}")
        
        contador = contador + 1
        # Si ya mostramos los primeros 5, paramos el ciclo
        if contador > 5:
            break
    print("-------------------------------------------------------")