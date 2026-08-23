import math
def generate_key(p,q):
    n=p*q
    phi=(p-1)*(q-1)
    e=2
    while math.gcd(e,phi)!=1:
        e+=1
    d=pow(e,-1,phi)
    return (e,n),(d,n)
def encryption(public_key,plain_text):
    e,n=public_key
    cipher=[]
    for char in plain_text:
        m=ord(char)
        c=pow(m,e,n)
        cipher.append(c)
    return cipher
def decryption(private_key,cipher_text):
    d,n=private_key
    message=""
    for c in cipher_text:
        m=pow(c,d,n)
        message+=chr(m)
    return message
def main():
    print("RSA Encryption and Decryption")
    p=int(input("Enter p: "))
    q=int(input("Enter q: "))
    plain_text=input("Enter the plaintext: ")
    public_key,private_key=generate_key(p,q)
    ciphertext=encryption(public_key,plain_text)
    plaintext=decryption(private_key,ciphertext)
    print("Public Key:",public_key)
    print("Private Key:",private_key)
    print("Ciphertext:",ciphertext)
    print("Plaintext:",plaintext)
if __name__=="__main__":
    main()