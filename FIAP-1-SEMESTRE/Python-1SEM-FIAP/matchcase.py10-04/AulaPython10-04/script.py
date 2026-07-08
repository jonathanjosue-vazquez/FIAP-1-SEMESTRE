#verificar se é letra ou consoante

letra = input("Digite letra: ").lower()

match letra:
    case 'a'| 'e'|'i'|'o'|'u':
        print("Vogal")
    case _:
        print("Consoante")
