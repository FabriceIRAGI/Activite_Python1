# morse_converter.py

MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.',  'F': '..-.', 'G': '--.',  'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-',  'L': '.-..',
    'M': '--', 'N': '-.',   'O': '---',  'P': '.--.',
    'Q': '--.-','R': '.-.', 'S': '...',  'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--','Z': '--..',
    '1': '.----','2': '..---','3': '...--','4': '....-',
    '5': '.....','6': '-....','7': '--...','8': '---..',
    '9': '----.','0': '-----',
    ',': '--..--','.': '.-.-.-','?': '..--..','/': '-..-.',
    '-': '-....-','(': '-.--.',')': '-.--.-',' ': '/'
}

def encode_to_morse(text):
    """Convertit un texte en morse."""
    return ' '.join(MORSE_CODE_DICT.get(char.upper(), '*') for char in text)

def decode_from_morse(code):
    """Convertit du morse en texte."""
    reverse_dict = {v: k for k, v in MORSE_CODE_DICT.items()}
    return ''.join(reverse_dict.get(symbol, '*') for symbol in code.split())

def main():
    print("🔤 Morse Code Converter")
    choice = input("Tape 'e' pour encoder ou 'd' pour décoder : ").lower()

    if choice == 'e':
        text = input("Entrez le texte à encoder : ")
        print("🔔 Morse :")
        print(encode_to_morse(text))
    elif choice == 'd':
        code = input("Entrez le code morse à décoder (séparé par des espaces) : ")
        print("🔔 Texte :")
        print(decode_from_morse(code))
    else:
        print("⛔ Choix invalide.")

if __name__ == "__main__":
    main()
