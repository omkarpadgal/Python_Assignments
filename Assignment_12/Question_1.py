def ChkVowel(No):
    if(No == 'a' or No == 'e' or No == 'i' or No == 'o' or No == 'u'):
        return True
    else:
        return False

def main():
    No = input("Enter character : ")

    if(ChkVowel(No.lower())):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()