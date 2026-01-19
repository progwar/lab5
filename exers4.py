#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == "__main__":
    dict = {
        1: 'car',
        2: 'car2',
        3: 'car3',
        4: 'car4',
        5: 'car5',
        6: 'car6',
        7: 'car7',
    }
    dict_items = dict.items()
    swapped = {v: k for k, v in dict_items}

    print("Исходный словарь:")
    for k, v in dict_items:
        print(f"{k}: {v}")
    print("Обратный словарь:")
    for k, v in swapped.items():
        print(f"{k}: {v}")