def main():
    cipherText = input("Enter the cipher text that you want to brute force: ")
    cipherText = cipherText.lower()
    brute_force_caesar(cipherText)

def decrypt_caesar(cipherText, shift):
    result = ""
    for x in range(0, len(cipherText)):
        char = cipherText[x]
        if char.isalpha():
            ascii_value = ord(char) - shift
            if ascii_value < 97:  
                ascii_value = ascii_value + 26
            result = result + chr(ascii_value)
        else:
            result = result + char
    
    return result

def brute_force_caesar(cipherText):
    print("Trying all shifts:")
    print("=" * 50)
    for x in range(1, 26):
        result = decrypt_caesar(cipherText, x)
        print(f"Shift {x:2d}: {result}")

main()