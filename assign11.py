def diffie_hellman(p,g,a,b):
    A=pow(g,a,p)
    B=pow(g,b,p)
    key1=pow(B,a,p)
    key2=pow(A,b,p)
    print("Alice Public Key:",A)
    print("Bob Public Key:",B)
    print("Alice Shared Key:",key1)
    print("Bob Shared Key:",key2)
    if key1==key2:
        print("Key Exchange is Successful")
    else:
        print("Key Exchange Failed")
def main():
    print("Diffie-Hellman Key Exchange")
    p=int(input("Enter prime number p: "))
    g=int(input("Enter primitive root g: "))
    a=int(input("Enter Alice private key: "))
    b=int(input("Enter Bob private key: "))
    diffie_hellman(p,g,a,b)
if __name__=="__main__":
    main()