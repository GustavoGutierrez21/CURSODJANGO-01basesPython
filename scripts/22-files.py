try:
    # Modo escritura, si el archivo no existe, lo crea
    with open('test.txt', mode='w') as my_file:
        text = my_file.write(":) ")

    # Modo lectura, archivo debe existir
    with open('test.txt', mode="r") as my_file:
        print(my_file.readlines())

    # primero lee y luego escribe
    with open('test.txt', mode="r+") as my_file:
        print(my_file.readlines())
        text = my_file.write("Hola mundo ")

    # modo append, agrega al final el texto
    with open('test.txt', mode='a') as my_file:
        text = my_file.write("123 ")
        print(text)

except FileNotFoundError:
    print("El archivo no existe.")
except Exception as err:
    print(f"Ocurrió un error: {err}")
