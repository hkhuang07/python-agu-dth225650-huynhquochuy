morse_code_dict = {'A':'.-'   , 'B':'-...' , 'C':'-.-.' , 'D':'-..'  , 'E':'.'    , 'F':'..-.' , 'G':'--.'  ,
                   'H':'....' , 'I':'..'   , 'J':'.---' , 'K':'-.-'  , 'L':'.-..' , 'M':'--'   , 'N':'-.'   ,
                   'O':'---'  , 'P':'.--.' , 'Q':'--.-' , 'R':'.-.'  , 'S':'...'  , 'T':'-'    , 'U':'..-'  ,
                   'V':'...-' , 'W':'.--'  , 'X':'-..-' , 'Y':'-.--' , 'Z':'--..' , '0':'-----', '1':'.----',
                   '2':'..---', '3':'...--', '4':'....-', '5':'.....', '6':'-....', '7':'--...', '8':'---..',
                   '9':'----.'}

def generate_morse_code(text):
    listCharacter = []
    for i in text:
        for key in morse_code_dict:
            if i.upper() == key:
                 listCharacter.append(morse_code_dict[key])
    #return ''.join(listCharacter)
    #return ''.join(str(element) for element in listCharacter)
    return ''.join(map(str,listCharacter))
                 
         
def main():
    morse = generate_morse_code("tin hoc!")
    print(morse)


if __name__ == '__main__': 
        main()