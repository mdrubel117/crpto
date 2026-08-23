def encrypt(text,key):
    result=""
    for i in range(len(text)):
        shift=ord(key[i].upper())-65
        if text[i].isupper():
            result+=chr((ord(text[i])-65+shift)%26+65)
        else:
            result+=chr((ord(text[i])-97+shift)%26+97)
    return result
def decrypt(text,key):
    result=""
    for i in range(len(text)):
        shift=ord(key[i].upper())-65
        if text[i].isupper():
            result+=chr((ord(text[i])-65-shift)%26+65)
        else:
            result+=chr((ord(text[i])-97-shift)%26+97)
    return result
def main():
    print("One Time Pad Cipher")
    plaintext=input("Enter plaintext: ")
    key=open("key.txt").read().strip()
    key=key[:len(plaintext)]
    encrypted=encrypt(plaintext,key)
    decrypted=decrypt(encrypted,key)
    print("\nRESULT")
    print("Original Text:",plaintext)
    print("Encrypted Text:",encrypted)
    print("Decrypted Text:",decrypted)
if __name__=="__main__":
    main()