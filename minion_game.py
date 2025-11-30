def minion_game(s):
    vowels = "AEIOU"
    stuart = sum(len(s) - i for i in range(len(s)) if s[i] not in vowels)
    kevin = sum(len(s) - i for i in range(len(s)) if s[i] in vowels)
    if stuart > kevin:
        print(f"Stuart {stuart}")
    elif stuart < kevin:
        print(f"Kevin {kevin}")
    else: print("Draw")

if __name__ == '__main__':
    s = input()
    minion_game(s)
