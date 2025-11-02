from data import get_book_text


def get_num_words(path_of_file):
    text = get_book_text(path_of_file)

    words = text.split()

    length = len(words)

    return length


def get_char_count(path_of_file):
    text = get_book_text(path_of_file)

    characters = text.lower()

    dic = {}

    for chars in characters:
        if chars not in dic:
            dic[chars] = 1
        else:
            dic[chars] += 1

    return dic


def sorted_dic(my_dict):
    for item in my_dict:
        if item.isalpha() == False:
            sort_the_dic = dict(
                sorted(my_dict.items(), key=lambda item: item[1], reverse=True)
            )

    return sort_the_dic
