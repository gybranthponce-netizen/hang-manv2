import random

def get_word(file_name):
    words = []
    with open(file_name, "r") as file:
        for line in file:
            words.append(line.strip())
    return random.choice(words)

# Función que dibuja al ahorcado 
def draw_hangman(errors):
    match errors:
        case 1:
            hangman = '''
            |---------
            |
            |
            |
            |_____
            '''
        case 2:
            hangman = '''
            |---------
            |     |
            |
            |
            |_____
            '''
        case 3:
            hangman = '''
            |---------
            |     |
            |     O
            |
            |_____
            '''
        case 4:
            hangman = '''
            |---------
            |     |
            |     O
            |     |
            |_____
            '''
        case 5:
            hangman = '''
            |---------
            |     |
            |     O
            |    /|\\
            |    /
            |_____
            '''
        case 6:
            hangman = '''
            |---------
            |     |
            |     O
            |    /|\\
            |    / \\
            |_____
            '''
        case _:
            hangman = ""
    print(hangman) 


def get_dashed_word(word, chars=""):
    dashed_word = "-" * len(word)
    for char in chars:
        new_word = ""
        for i in range(len(word)):
            if word[i] == char:
                new_word += char
            else:
                new_word += dashed_word[i]
        dashed_word = new_word
    return dashed_word


def game():
    print("Bienvenido al juego del Ahorcado")
    choices_menu = "Elige la categoría para jugar"
    choices_menu += "\n1. Comidas\n2. Animales\n3. Equipos:\n"
    choice = input(choices_menu).lower()

    if choice == "1" or choice == "comidas":
        word = get_word("comidas.txt")
    elif choice == "2" or choice == "animales":
        word = get_word("animales.txt")
    elif choice == "3" or choice == "equipos":
        word = get_word("equipos.txt")
    else:
        print("Opción Incorrecta")
        return

    chars = ""
    errors = 0
    print(get_dashed_word(word, chars))

    while True:
        char = input("Ingresa una letra o la palabra completa: ").lower()

        # Si adivina la palabra completa
        if char == word:
            print("¡Ganaste! La palabra era:", word)
            break

        
        elif len(char) == 1 and char in word:
            chars += char
            dashed_word = get_dashed_word(word, chars)
            print(dashed_word)
            if "-" not in dashed_word:
                print("¡Ganaste! La palabra era:", word)
                break
        else:
            errors += 1
            draw_hangman(errors)
            if errors >= 6:
                print("¡Perdiste! La palabra era:", word)
                break


if __name__ == "__main__":
    game()

    #fin

    