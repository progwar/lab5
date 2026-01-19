#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

if __name__ == '__main__':
    trains = []

    while True:
        command = input(">>> ").lower()

        if command == 'exit':
            break

        elif command == 'add':
            dest = input("Куда? ")
            num = input("Номер поезда? ")
            time = input("Во сколько? ")

            train = {
                'dest': dest,
                'num': num,
                'time': time,
            }

            trains.append(train)
            print(f"Поезд {num} добавлен")

        elif command == 'list':
            if not trains:
                print("Нет поездов")
                continue

            print("\nВсе поезда:")
            for train in sorted(trains, key=lambda x: x['dest']):
                print(f"{train['dest']:15} {train['num']:10} {train['time']:8}")

        elif command.startswith('select '):
            t = command.split(' ', 1)[1]
            found = []
            for train in trains:
                if train['time'] > t:
                    found.append(train)

            if found:
                print(f"\nПоезда после {t}:")
                for train in found:
                    print(f"№{train['num']} {train['dest']} в {train['time']}")
            else:
                print("Нет таких поездов")

        elif command == 'help':
            print("add - добавить поезд")
            print("list - список поездов")
            print("select <время> - поезда после времени")
            print("help - помощь")
            print("exit - выход")

        else:
            print(f"Неизвестная команда {command}", file=sys.stderr)