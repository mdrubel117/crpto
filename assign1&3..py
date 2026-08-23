def caesar_encrypt(text, shift=3):
    result = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result
def caesar_decrypt(text, shift=3):
    result = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result += char
    return result
def transposition_encrypt(text, width):
    result = ""
    while len(text) % width != 0:
        text += "X"
    for col in range(width):
        for row in range(0, len(text), width):
            result += text[col+row]
    return result
def transposition_decrypt(text, width):
    result = ""
    rows = len(text) // width
    for row in range(rows):
        for col in range(width):
            result += text[col * rows + row]
    return result.rstrip("X")
def main():
    print("Caesar-Transposition Cipher")
    plaintext = input("Enter plaintext: ")
    width=int(input("Enter width for Transposition Cipher:"))
    encrypted1 = caesar_encrypt(plaintext)
    encrypted2 = transposition_encrypt(encrypted1, width)
    decrypted3 = transposition_decrypt(encrypted2, width)
    decrypted4 = caesar_decrypt(decrypted3)
    print("\nRESULT")
    print("Original Text:", plaintext)
    print("Caesar Cipher:", encrypted1)
    print("Transposition Cipher:", encrypted2)
    print("Decrypted Text:", decrypted4)
if __name__=="__main__":
    main()
#pre_lab:Caesar Cipher followed by Transposition Cipher. Then perform the reverse operation to get the original plaintext.
#Example:
#Plaintext: Computer Science
#Caesar Cipher: Frpsxwhu Vflhqfh (Character 3 to the right)
#Transposition Cipher: Fwthrlphus qxVf (Width is 5)

#1.Suppose you are given a line of text as a plaintext, find out the corresponding Caesar Cipher.
    #(i.e. character three to the right modulo 26). A → shift 3 → D,B → E,Z → C (wrap using %26).
    #Then perform the reverse operation to get original plaintext.
#3. Consider the plaintext “DEPARTMENT OF COMPUTER SCIENCE AND TECHNOLY UNIVERSITY OF RAJSHAHI BANGLADESH”.
    # find out the corresponding Transposition Cipher (Take width as input).
    #  Then perform the reverse operation to get original plaintext.
    #Plaintext: HELLO WORLD
    #HELLOWORLD
    #Width: 3m
    #HEL
    #LOW
    #ORL
    #DXX    