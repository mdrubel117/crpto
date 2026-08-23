def transposition_encrypt(text, width):
    result = ""
    while len(text) % width != 0:
        text += "X"
    for col in range(width):
        for row in range(0, len(text), width):
            result += text[row + col]
    return result
def transposition_decrypt(text, width):
    result = ""
    rows = len(text) // width
    for row in range(rows):
        for col in range(width):
            result += text[col * rows + row]
    return result
def main():     #MAIN PROGRAM
    print("Double Transposition Cipher Program")
    plaintext = input("Enter plaintext: ")
    width1 = int(input("Enter first width: "))
    width2 = int(input("Enter second width: "))
    encrypted1 = transposition_encrypt(plaintext, width1)
    encrypted2 = transposition_encrypt(encrypted1, width2)
    decrypted3 = transposition_decrypt(encrypted2, width2)
    decrypted4 = transposition_decrypt(decrypted3, width1)
    decrypted = decrypted4.rstrip("X")
    print("\nRESULT")
    print("Original Text:", plaintext)
    print("1st Encryption:", encrypted1)
    print("2nd Encryption:", encrypted2)
    print("Decrypted Text:", decrypted)
if __name__ == "__main__":
    main()
    #Find out corresponding double Transposition Cipher of the above plaintext. 
        # Then perform the reverse operation to get original plaintext.