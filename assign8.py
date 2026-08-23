import hashlib
def md5(text):
    encoded=text.encode()
    hash_value=hashlib.md5(encoded)
    return hash_value.hexdigest()
def main():
    text=input("Enter the text: ")
    hash_value=md5(text)
    print("MD5 Hash:",hash_value)
    print("Original Value:",text)
if __name__=="__main__":
    main()