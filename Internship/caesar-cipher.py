def encrypt(text, s):
    result = ""


    for char in text:
   
        if char.isupper():
            result += chr((ord(char) + s - 65) % 26 + 65)

      
        elif char.islower():
            result += chr((ord(char) + s - 97) % 26 + 97)

        
        else:
            result += char

    return result


def decrypt(text, s):
    result = ""


    for char in text:
       
        if char.isupper():
            result += chr((ord(char) - s - 65) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - s - 97) % 26 + 97)

   
        else:
            result += char

    return result



text = input("Enter the text to encrypt: ")
s = int(input("Enter the shift number: "))
encrypted_text = encrypt(text, s)
print("Encrypted Text: " + encrypted_text)


decrypt_text = input("Enter the text to decrypt: ")
decrypt_shift = int(input("Enter the shift number for decryption: "))
decrypted_text = decrypt(decrypt_text, decrypt_shift)
print("Decrypted Text: " + decrypted_text)