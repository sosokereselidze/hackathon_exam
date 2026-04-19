#4 nested list maximum finder
def nested_list_max(list):
    max = 0
    for i in list:
        if type(i) == list:
            for j in i:
                if j > max:
                    max = j
        else:
            if i > max:
                max = i
    return max
print(nested_list_max([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
