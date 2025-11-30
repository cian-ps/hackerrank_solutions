def merge_the_tools(string, k):
    l= []
    for i in range(0, len(string), k):
        l.append(string[i:i+k])
    master_list = []
    for i in l:
        seen = []
        char_list = []
        for char in i:
            if char not in seen:
                char_list.append(char)
                seen.append(char)
        master_list.append(char_list)
    for i in master_list:
        print("".join(i))


if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
