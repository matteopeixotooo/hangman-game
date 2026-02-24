import random

stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

print("⚡ WELCOME TO THE ELECTRIC HANGING GAME ⚡")

user_choice = int(input("Escolha o idioma das palavras / Select the language of the words: (1 for portuguese and 2 for english): "))
if user_choice == 1:
    word_list = ["tensao", "corrente", "potencia", "resistencia", "impedancia",
    "reatancia", "indutancia", "capacitancia", "transformador", "gerador",
    "motor", "inversor", "retificador", "subestacao", "disjuntor",
    "fusivel", "aterramento", "isolamento", "linha_transmissao", "barramento",
    "osciloscopio", "multimetro", "frequencia", "fase", "neutro",
    "potencia_ativa", "potencia_reativa", "potencia_aparente", "fator_potencia", "harmonicas",
    "controlador", "sensor", "atuador", "clp", "scada",
    "energia_solar", "fotovoltaico", "eolica", "bateria", "no_break",
    "cabos", "condutores", "blindagem", "curto_circuito", "sobrecarga"]

elif user_choice == 2:
    word_list = ["voltage", "current", "power", "resistance", "impedance",
    "reactance", "inductance", "capacitance", "transformer", "generator",
    "motor", "inverter", "rectifier", "substation", "circuit_breaker",
    "fuse", "grounding", "insulation", "transmission_line", "busbar",
    "oscilloscope", "multimeter", "frequency", "phase", "neutral",
    "active_power", "reactive_power", "apparent_power", "power_factor", "harmonics",
    "controller", "sensor", "actuator", "plc", "scada",
    "solar_energy", "photovoltaic", "wind_energy", "battery", "ups",
    "cables", "conductors", "shielding", "short_circuit", "overload"]

var = random.choice(word_list)
num_chars = len(var)
list_2 = []
white_spaces = []

for i in range(num_chars):
    white_spaces.append("_")

word = ""
for char in white_spaces:
    word += char + " "
print(f"The word has {num_chars} letters: " + word)

for letters in range(num_chars):
    list_2.append(var[letters])

win = num_chars
errors = 6
while win != 0 or errors == 0:
    user_letter = str(input("Please, choose a letter: ").lower())
    if user_letter in list_2:
        print(stages[errors])
        print("The letter you chose is in the word! \n")
        check = []
        i = 0
        for i in range(num_chars):
            if user_letter == list_2[i]:
                check.append(i)
                i += 1

        x = len(check)
        for i in range(x):
            value = check[i]
            for j in range(num_chars):
                if user_letter == list_2[j]:
                    white_spaces[value] = user_letter
                    j += 1

        word = ""
        for char in white_spaces:
            word += char + " "
        print(word)
        win = white_spaces.count("_")
        if win == 0:
            print("CONGRATULATIONS!!! YOU WIN!")
    else:
        errors -= 1
        if errors != 0:
            print(stages[errors])
            print("Try again, the letter doesn't in the word")
            print(word)

        else:
            print(stages[errors])
            print("GAME OVER, YOU LOSE!!!"
                  "The word was " + var.upper())
            break
