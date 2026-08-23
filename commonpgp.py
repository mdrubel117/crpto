from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Cipher import DES3,PKCS1_OAEP
from Crypto.Util.Padding import pad,unpad
import secrets,zlib
A=RSA.generate(2048) # Sender private key
B=RSA.generate(2048) # Receiver private key
A_pub=A.publickey() # Sender public key
B_pub=B.publickey() # Receiver public key
def encrypt(msg):
    m=msg.encode() # Convert message to bytes
    h=SHA256.new(m) # Create message hash
    s=pkcs1_15.new(A).sign(h) # Create digital signature
    data=zlib.compress(s+m) # Compress signature and message
    k=DES3.adjust_key_parity(secrets.token_bytes(16)) # Generate session key
    c=DES3.new(k,DES3.MODE_ECB).encrypt(pad(data,8)) # Encrypt data with session key
    ek=PKCS1_OAEP.new(B_pub).encrypt(k) # Encrypt session key with receiver public key
    return m,h,s,k,c,ek
def decrypt(c,ek):
    k=PKCS1_OAEP.new(B).decrypt(ek) # Decrypt session key
    data=DES3.new(k,DES3.MODE_ECB).decrypt(c) # Decrypt encrypted data
    data=zlib.decompress(unpad(data,8)) # Decompress data
    s,m=data[:256],data[256:] # Separate signature and message
    pkcs1_15.new(A_pub).verify(SHA256.new(m),s) # Verify sender signature
    return k,m
msg=input("Enter message: ") # Take plaintext message
m,h,s,k,c,ek=encrypt(msg) # Perform authentication and encryption
print("\n AUTHENTICATION ")
print("Hash:",h.hexdigest()) # Display hash
print("Digital Signature:",s.hex()) # Display digital signature
print("\n CONFIDENTIALITY FOR TRANSMITTING DATA ")
print("Session Key:",k.hex()) # Display session key
print("Encrypted Session Key:",ek.hex()) # Display encrypted session key
print("Encrypted Data:",c.hex()) # Display encrypted data
print("Transmission: Successful") # Transmission completed
dk,rm=decrypt(c,ek) # Decrypt transmitted message
print("Decrypted Session Key:",dk.hex()) # Display decrypted key
print("Original Message:",rm.decode()) # Display original message
print("Authentication: Successful") # Authentication verified
print("Confidentiality: Successful") # Confidentiality verified
with open("data.bin","wb") as f:f.write(c) # Store encrypted data
with open("key.bin","wb") as f:f.write(ek) # Store encrypted session key
print("\n CONFIDENTIALITY FOR STORING DATA ")
print("Session Key:",k.hex()) # Display session key
print("Encrypted Session Key:",ek.hex()) # Display encrypted key
print("Encrypted Data:",c.hex()) # Display encrypted data
print("Data stored successfully") # Data stored securely
with open("data.bin","rb") as f:c=f.read() # Read stored data
with open("key.bin","rb") as f:ek=f.read() # Read stored key
dk,rm=decrypt(c,ek) # Decrypt stored data
print("Decrypted Session Key:",dk.hex()) # Display decrypted key
print("Original Stored Data:",rm.decode()) # Display stored message
print("Authentication: Successful") # Verify authentication
print("Confidentiality: Successful") # Verify confidentiality
print("\nAUTHENTICATION AND CONFIDENTIALITY ")
print("Hash:",h.hexdigest()) # Display hash
print("Digital Signature:",s.hex()) # Display signature
print("Session Key:",k.hex()) # Display session key
print("Encrypted Session Key:",ek.hex()) # Display encrypted key
print("Encrypted Data:",c.hex()) # Display encrypted data
print("Decrypted Session Key:",dk.hex()) # Display decrypted key
print("Original Message:",rm.decode()) # Display original message
print("Authentication: Successful") # Authentication verified
print("Confidentiality: Successful") # Confidentiality verified