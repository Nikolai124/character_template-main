from jinja2 import Environment, FileSystemLoader, select_autoescape
import random
import os


def main():
    os.makedirs('characters', exist_ok=True)
    card = int(input("Сколько карточек вы хотите сделать? "))
    for i in range(card):
        env = Environment(
            loader=FileSystemLoader('.'),
            autoescape=select_autoescape(['html'])
        )
        template = env.get_template('template.html')

        name = input("Введите имя персонажа: ")
        race = ['человек',
                'эльф',
                'дракон',
                'фея',
                'волк',
                'гигант',
                'орк',
                'орёл'
                ]
        character_classes = ['маг', 'воин', 'бард', 'ассасин', 'охотник']
        character_race = int(input("Выберите расу из предложенно списка(1-человек, 2-эльф, 3-дракон, 4-фея, 5-волк, 6-гигант, 7-орк, 8-орёл): "))
        character_class = int(input("Выберите класс из предложенно списка(1-маг, 2-воин, 3-бард, 4-ассасин, 5-охотник): "))
        character_class = character_classes[character_class - 1]

        clases_base = {
            'маг': {
                'skills': ['Стрела ледяного огня', 'Снятие проклятия', 'Огненный взрыв', 'Обледенение', 'Ледяное копье', 'Конус холода', 'Прилив сил', 'Морозный доспех'],
                'strength': random.randint(1,3),
                'agility': random.randint(1,3),
                'intelligence': 15,
                'luck': random.randint(1,3),
                'temper': random.randint(1,3),
                'image': '../images/wizard.png'
            },
            'воин': {
                'skills': ['Блок щитом', 'Казнь', 'Рывок', 'Боевой крик', 'Вихрь', 'Парирование', 'Мощный удар', 'Глубокие раны'],
                'strength': 15,
                'agility': random.randint(1,3),
                'intelligence': random.randint(1,3),
                'luck': random.randint(1,3),
                'temper': random.randint(1,3),
                'image': '../images/warrior.png'
            },
            'бард': {
                'skills': ['Аккорды ветра', 'Аккорды воды', 'Исцеление', 'Соната жизни', 'Пауза', 'Плач сирен', 'Песнь ветра', 'Реквием'],
                'strength': random.randint(1,3),
                'agility':random.randint(1,3) ,
                'intelligence': random.randint(1,3),
                'luck': random.randint(1,3),
                'temper': 15,
                'image': '../images/bard.png'
            },
            'ассасин': {
                'skills': ['Отравление', 'Взлом замка', 'Подлый трюк', 'Исчезновение', 'Ложный выпад', 'Внезапный удар', 'Ошеломление', 'Спринт'],
                'strength': random.randint(1,3),
                'agility': random.randint(1,3),
                'intelligence': random.randint(1,3),
                'luck': 15,
                'temper': random.randint(1,3),
                'image': '../images/assasin.png'
            },
            'охотник': {
                'skills': ['Верный выстрел', 'Чародейский выстрел', 'Стенающая стрела', 'Стрелы ветра', 'Призыв питомца', 'Глаз зверя', 'Осветительная ракета', 'Приручение животного'],
                'strength': random.randint(1,3),
                'agility': 15,
                'intelligence': random.randint(1,3),
                'luck': random.randint(1,3),
                'temper': random.randint(1,3),
                'image': '../images/archer.png'
            }
        }

        skills = random.sample(clases_base[character_class]['skills'], 3)

        rendered_page = template.render(
            name=name,
            race=race[character_race - 1],
            character_class=character_class,
            strength=clases_base[character_class]['strength'],
            agility=clases_base[character_class]['agility'],
            intelligence=clases_base[character_class]['intelligence'],
            luck=clases_base[character_class]['luck'],
            temper=clases_base[character_class]['temper'],
            image=clases_base[character_class]['image'],
            first_skill=skills[0],
            second_skill=skills[1],
            third_skill=skills[2]
            )

        with open(f'characters/index{i + 1}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)


if __name__ == "__main__":
    main()