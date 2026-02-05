gastos = []
while True:
    print(
        "1. Agregar gastos\n"
        "2. Ver gastos\n"
        "3. Ver total\n"
        "4. Salir"
    )

    opcion = input("Elige una opción: ")

    if opcion == "1":
        print("Agregar gasto")

        try:
            monto = int(input("Monto del gasto: "))
        except ValueError:
            print("❌ Debes ingresar un número")
            continue  # vuelve al menú

        categoria = input("Categoría (comida, transporte, ocio, etc.): ")
        
        descripcion = input("Descripción: ")

        gasto = {
            "monto": monto,
            "categoria": categoria,
            "descripcion": descripcion
        }

        gastos.append(gasto)
        print("Gasto agregado correctamente ✅")
        print("-"*30)

    elif opcion == "2":
        if not gastos:
            print("No hay gastos que mostrar aún.")
        else:
            for gasto in gastos:
                print(f"Monto: {gasto['monto']}")
                print(f"Categoría: {gasto['categoria']}")
                print(f"Descripción: {gasto['descripcion']}")
                print("-" * 30)

    elif opcion == "3":
        total = 0
        for gasto in gastos:
            total += gasto["monto"]
        print(f"💰 Total de gastos: {total}")
        print("-"*30)

    elif opcion == "4":
        print("Saliendo del programa👋")
        break

    else:
        print("No se reconoció la opción")