texto = str(input("Ingrese El Texto a Cifrar: "))
desplazamiento = int(input("Ingrese El Desplazamiento del cifrado: "))
resultado = ""
for caracter in texto: 
    if caracter.isalpha():
        base = ord('A') if caracter.isupper() else ord('a') 
        nueva_pos = (ord(caracter) - base + desplazamiento) % 26 
        resultado += chr(base + nueva_pos) 
    else: resultado += caracter 
    resultado

print("La palabra a Cifrar es: ", texto)
print("La palabra cifrada es: ", resultado)
