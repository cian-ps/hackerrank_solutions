def count_substring(string, sub_string):
    count = 0
    while len(string) >= len(sub_string):
        if string[:len(sub_string)] == sub_string:
            count += 1
        l = list(string)
        l.pop(0)
        string = "".join(l)
    return count

