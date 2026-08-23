import hashlib
def sha1(text):
    encoded=text.encode()
    hash_value=hashlib.sha1(encoded)
    return hash_value.hexdigest()
def main():
    text=input("Enter the text: ")
    hash_value=sha1(text)
    print("SHA-1 Hash:",hash_value)
    print("Original Value:",text)
if __name__=="__main__":
    main()