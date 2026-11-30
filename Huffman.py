import heapq

def contar_frecuencias(texto):
    frecuencias = {}
    for caracter in texto:
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias

def construir_arbol(frecuencias):
    # Cada elemento es (frecuencia, desempate, nodo). Un nodo es un caracter o un par (izq, der)
    cola = [(frec, i, car) for i, (car, frec) in enumerate(sorted(frecuencias.items()))]
    heapq.heapify(cola)

    # Decisión voraz: unir siempre los dos nodos de menor frecuencia
    desempate = -1
    while len(cola) > 1:
        frec_izq, _, izq = heapq.heappop(cola)
        frec_der, _, der = heapq.heappop(cola)
        heapq.heappush(cola, (frec_izq + frec_der, desempate, (izq, der)))
        desempate -= 1

    return cola[0][2]

def generar_codigos(nodo, codigo, codigos):
    if isinstance(nodo, str):
        codigos[nodo] = codigo or "0"  # "0" si el texto tiene un solo caracter distinto
    else:
        generar_codigos(nodo[0], codigo + "0", codigos)
        generar_codigos(nodo[1], codigo + "1", codigos)
    return codigos

def codificar(texto, codigos):
    return "".join(codigos[caracter] for caracter in texto)

def decodificar(binario, codigos):
    inverso = {codigo: caracter for caracter, codigo in codigos.items()}
    texto = ""
    actual = ""
    for bit in binario:
        actual += bit
        if actual in inverso:
            texto += inverso[actual]
            actual = ""
    return texto

texto = input("Ingresa un texto: ")

if texto == "":
    print("El texto no puede estar vacío")
else:
    frecuencias = contar_frecuencias(texto)
    codigos = generar_codigos(construir_arbol(frecuencias), "", {})

    print("\nCaracter | Frecuencia | Código")
    for caracter in sorted(frecuencias):
        print(f"{caracter!r:^8} | {frecuencias[caracter]:^10} | {codigos[caracter]}")

    comprimido = codificar(texto, codigos)
    print(f"\nCosto total del árbol: {len(comprimido)} bits")
    print(f"Texto codificado: {comprimido}")
    print(f"Texto decodificado: {decodificar(comprimido, codigos)}")
