import random
def lehmann(p,k):
    if p<=1:
        return False
    if p==2 or p==3:
        return True
    if p%2==0:
        return False
    for i in range(k):
        a=random.randint(2,p-2)
        r=pow(a,(p-1)//2,p)
        if r!=1 and r!=p-1:
            return False
    return True
def main():
    print("Lehmann Primality Test")
    p=int(input("Enter number P: "))
    k=int(input("Enter number of iterations: "))
    if lehmann(p,k):
        print(p,":is probably PRIME")
    else:
        print(p,":is Not prime")
if __name__=="__main__":
    main()