def descifrar_cesar(texto_cifrado, clave_prueba):

    resultado = ""

    for letra in texto_cifrado:
        if letra.isalpha():
            ascii_offset = 65 if letra.isupper() else 97

            original = ord(letra) - ascii_offset

            nuevo = (original - clave_prueba) % 26

            letra_decifrada = chr(nuevo + ascii_offset)
            resultado += letra_decifrada
        else:
            resultado += letra
    return resultado

if __name__ == "__main__":

    mensaje_interceptado = "Qnszc jx rjotw vzj Bnsitbx"

    print(f"Interceptado: {mensaje_interceptado}")
    print("-" * 40)
    print("Iniciando ataque de fuerza bruta---")
    print("-" * 40)


    for intento_clave in range(1, 26):

        mensaje_hackeado = descifrar_cesar(mensaje_interceptado, intento_clave)


        print(f"Clave {intento_clave:02}: {mensaje_hackeado}")