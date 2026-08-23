def is_prime(p):
    for i in range(2,p):
        if p%i==0:
            return False
    return p>1
def is_primitive_root(g,p):
    values=[]
    for i in range(1,p):
        values.append(pow(g,i,p))
    return len(set(values))==p-1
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
    if not is_prime(p):
        print("p is not prime")
        return
    g=int(input("Enter primitive root g: "))
    if not is_primitive_root(g,p):
        print("g is not a primitive root")
        return
    a=int(input("Enter Alice private key: "))
    b=int(input("Enter Bob private key: "))
    diffie_hellman(p,g,a,b)
if __name__=="__main__":
    main()