#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == "__main__":
    text = input("Введите данные: ")

    v = set('аеёиоуыэюя')

    count = 0
    for char in text.lower():
        if char in v:
            count += 1

    print(f"Количество гласных: {count}")