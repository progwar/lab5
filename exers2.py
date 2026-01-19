#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == "__main__":
    a = set(input("Введите первую строку: ").lower())
    b = set(input("Введите вторую строку: ").lower())
    c = a.intersection(b)
    print(f"Общие символы: {c}")