from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Cipher import DES3,PKCS1_OAEP
from Crypto.Util.Padding import pad,unpad
import secrets,zlib
A=RSA.generate(2048) # Sender private key তৈরি
B=RSA.generate(2048) # Receiver private key তৈরি
A_pub=A.publickey() # Sender public key তৈরি
B_pub=B.publickey() # Receiver public key তৈরি
def encrypt(msg):
    m=msg.encode() # Message bytes-এ convert
    h=SHA256.new(m) # Message-এর hash তৈরি
    s=pkcs1_15.new(A).sign(h) # Private key দিয়ে signature তৈরি
    data=zlib.compress(s+m) # Signature ও message compress
    k=DES3.adjust_key_parity(secrets.token_bytes(16)) # Random session key তৈরি
    c=DES3.new(k,DES3.MODE_ECB).encrypt(pad(data,8)) # Session key দিয়ে data encrypt
    ek=PKCS1_OAEP.new(B_pub).encrypt(k) # Receiver public key দিয়ে session key encrypt
    return m,h,s,k,c,ek
def decrypt(c,ek):
    k=PKCS1_OAEP.new(B).decrypt(ek) # Receiver private key দিয়ে session key decrypt
    data=DES3.new(k,DES3.MODE_ECB).decrypt(c) # Session key দিয়ে data decrypt
    data=zlib.decompress(unpad(data,8)) # Data decompress
    s,m=data[:256],data[256:] # Signature ও message আলাদা
    pkcs1_15.new(A_pub).verify(SHA256.new(m),s) # Public key দিয়ে signature verify
    return k,m
msg=input("Enter message: ") # User থেকে message নেওয়া
m,h,s,k,c,ek=encrypt(msg) # Message encrypt ও sign করা
# 1. AUTHENTICATION - Q12,Q13
print("\nAUTHENTICATION")
print("Hash:",h.hexdigest()) # Hash দেখানো
print("Digital Signature:",s.hex()) # Digital signature দেখানো
# 2. CONFIDENTIALITY FOR TRANSMITTING DATA - Q12
print("\nCONFIDENTIALITY FOR TRANSMITTING DATA ")
print("Session Key:",k.hex()) # Session key দেখানো
print("Encrypted Session Key:",ek.hex()) # Encrypted key দেখানো
print("Encrypted Data:",c.hex()) # Encrypted data দেখানো
print("Transmission: Successful") # Data transmission দেখানো
dk,rm=decrypt(c,ek) # Receiver data decrypt করে
print("Decrypted Session Key:",dk.hex()) # Decrypted key দেখানো
print("Original Message:",rm.decode()) # Original message দেখানো
print("Authentication: Successful") # Authentication সফল
print("Confidentiality: Successful") # Confidentiality সফল
# 3. CONFIDENTIALITY FOR STORING DATA - Q13,Q14
with open("data.bin","wb") as f:f.write(c) # Encrypted data file-এ store
with open("key.bin","wb") as f:f.write(ek) # Encrypted key file-এ store
print("\n CONFIDENTIALITY FOR STORING DATA ")
print("Session Key:",k.hex()) # Session key দেখানো
print("Encrypted Session Key:",ek.hex()) # Encrypted key দেখানো
print("Encrypted Data:",c.hex()) # Encrypted data দেখানো
print("Data stored successfully") # Data storage সফল
with open("data.bin","rb") as f:c=f.read() # Stored data read
with open("key.bin","rb") as f:ek=f.read() # Stored key read
dk,rm=decrypt(c,ek) # Stored data decrypt
print("Decrypted Session Key:",dk.hex()) # Decrypted key দেখানো
print("Original Stored Data:",rm.decode()) # Stored message দেখানো
print("Authentication: Successful") # Stored data authenticate
print("Confidentiality: Successful") # Stored data confidential
# 4. AUTHENTICATION AND CONFIDENTIALITY - Q14
print("\n AUTHENTICATION AND CONFIDENTIALITY ")
print("Hash:",h.hexdigest()) # Hash দেখানো
print("Digital Signature:",s.hex()) # Signature দেখানো
print("Session Key:",k.hex()) # Session key দেখানো
print("Encrypted Session Key:",ek.hex()) # Encrypted key দেখানো
print("Encrypted Data:",c.hex()) # Encrypted data দেখানো
print("Decrypted Session Key:",dk.hex()) # Decrypted key দেখানো
print("Original Message:",rm.decode()) # Original message দেখানো
print("Authentication: Successful") # Authentication সফল
print("Confidentiality: Successful") # Confidentiality সফল
#12. Write a program to implement the following services of PGP. You have to follow all the steps mentionedin the algorithms.
#a. Authentication
#b. Confidentiality for transmitting data.
#13. Write a program to implement the following services of PGP. You have to follow all the steps mentionedin the algorithms.
#a. Authentication.
#b. Confidentiality for storing data.
#14. Write a program to implement the following services of PGP. You have to follow all the steps mentionedin the algorithms.
#a. Confidentiality for storing data.
#b. Authentication and Confidentiality.