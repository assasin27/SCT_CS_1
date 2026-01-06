alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 
't', 'u', 'v', 'w', 'x', 'y', 'z']

def encryption(text,shift):
    output=""
    for t in text:
        if t==" ":
            output=output + " "
        else:
            pos=(alphabet.index(t)+shift)%26
            en=alphabet[pos] 
            output=output+en
    print("Encrypted message is: "+output)


def decryption(text,shift):
    output=""
    for t in text:
        if t==" ":
            output=output + " "
        else:
            pos=(alphabet.index(t)-shift)%26
            de=alphabet[pos] 
            output=output+de
    print("Decrypted message is: "+output)

choice=(input("Do you want to encrypt or decrypt? ")).lower()
text=(input("Enter the message: ")).lower()
shift=int(input("Enter shift key: "))

if choice=="encrypt":
    encryption(text,shift)

elif choice=="decrypt":
    decryption(text,shift)

else:
    print("Invalid Choice!")