import string
def ceaser_cipher(text, shift, mode):
    result='' 
    if mode=='decryption':
        shift=-shift
    for char in text:
        if 'a'<=char<='z':
            start_index=ord('a')
            position=ord(char)-start_index
            relative_index=(position+shift)%26
            result+=chr(relative_index+start_index)
        elif 'A'<=char<='Z':
            start_index=ord('A')
            position=ord(char)-start_index
            relative_index=(position+shift)%26
            result+=chr(relative_index+start_index)
    return result

def ask_again(con=False):
    while True:
        if con:
            choice=input("Do you want to convert again? (y/n)")
        else:
            choice=input("Do you want to convert?(y/n)")
        if choice.lower()=='y':
            return True
        elif choice.lower()=='n':
            return False
        else:
            print("Invalid input")
        ceaser=ask_again(True)
    



if __name__=="__main__":
    print("---ceaser cipher---")
    ceaser=ask_again()
    

while ceaser:
    choices=input("Do you want encryption or decryption:(e/d)")
    text=input("Enter the text to be converted:")
    shift=int(input("Enter a shift value:(integer value)"))
    if choices.lower()=='e':
        print("Your encrypted text is: ",ceaser_cipher(text,shift,mode='encryption'))
    elif choices.lower() == 'd':
        print("Your decrypted text is: ",ceaser_cipher(text,shift,mode='decryption'))
    else:
        print("You entered wrong input.")
    ceaser=ask_again(con=True)

print("Exiting Ceaser Cipher converter...")

