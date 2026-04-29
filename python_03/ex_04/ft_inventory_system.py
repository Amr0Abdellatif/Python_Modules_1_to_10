#!/usr/bin/env python3


import sys

def parse_input(habibi_input: list)-> dict:
    inventory_dic: dict = {}

    for token in habibi_input:
        try:
            component = token.split(':')
            if len(component) != 2:
                raise ValueError("Input formate error: '<item>:<quantity>'")
            inventory_dic[component[0]] = int(component[1])
        except ValueError as e:
            print(f"{e}")
    return inventory_dic


def delete_duplicate(dictionary: dict) -> dict:
    i: int = 0
    j: int = 0
    dic_lst = list(dictionary)
    lenght = len(dic_lst)

    while i < lenght:
        j = 0
        while j < lenght:
            if dic_lst[i] == dic_lst[j + 1]:
                del dictionary[j + 1]
                lenght = len(dic_lst)
                j = 0
            j += 1
        lenght = len(dic_lst)
        i += 1


def inventory_sys():
    habibi_input = sys.argv[1:].copy()
    dictionary = parse_input(habibi_input)

    for item in dictionary:
        print(f"{item}: {dictionary[item]}")

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
