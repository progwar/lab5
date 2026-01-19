#!/usr/bin/env python3
# -*- coding: utf-8 -*-

if __name__ == "__main__":
    school = {
        '1a': 29,
        '1б': 26,
        '2б': 33,
        '6a': 26,
        '7в': 32,
    }

    school['2б'] = 28
    print(f"а) В классе 2б теперь {school['2б']} учащихся")

    school['9д'] = 31
    print(f"б) Добавлен новый класс 9д с {school['9д']} учащимися")

    del school['6a']
    print("в) Класс 6a был расформирован")

    tot_stud = sum(school.values())
    print(f"\nОбщее количество учащихся в школе: {tot_stud}")

    for k, v in school.items():
        print(f"{k}: {v}")