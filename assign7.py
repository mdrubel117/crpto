import random
def rabin_miller(p,k):
    if p<=1:
        return False
    if p==2 or p==3:
        return True
    if p%2==0:
        return False
    m=p-1
    b=0
    while m%2==0:
        m=m//2
        b=b+1
    for i in range(k):
        a=random.randint(2,p-2)
        z=pow(a,m,p)
        if z==1 or z==p-1:
            continue
        for j in range(b-1):
            z=pow(z,2,p)
            if z==p-1:
                break
        else:
            return False
    return True
def main():
    print("Rabin-Miller Primality Test")
    p=int(input("Enter number P: "))
    k=int(input("Enter number of iterations: "))
    if rabin_miller(p,k):
        print(p,"is probably PRIME")
    else:
        print(p,"is COMPOSITE")
if __name__=="__main__":
    main()