def cifrar_cesar(texto, desplazamiento):
    resultado = ""

    for letra in texto:
        if letra.isalpha():
            ascii_offset = 65 if letra.isupper() else 97

            original = ord(letra) - ascii_offset

            nuevo = (original + desplazamiento) % 26

            letra_cifrada = chr(nuevo + ascii_offset)

            resultado += letra_cifrada
        else:
            resultado += letra
        
    return resultado
if __name__ == "__main__":
    # --- Pruebas ---
    mensaje_secreto = "Linux es mejor que Windows"
    clave = 5

    encriptado = cifrar_cesar(mensaje_secreto, clave)

    print(f"Texto Plano: {mensaje_secreto}")
    print(f"Cifrado: {encriptado}")