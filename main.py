import time
import json

FILE_JSON = "persons.json"
FILE_JSON_TOKEN = "token.json"


class Person:
    def __init__(self, name, damage, warne, lvl, price):
        self.name = name
        self.damage = damage
        self.warne = warne
        self.lvl = lvl
        self.price = price

    def damage_app(self, value):
        self.damage += value

    def warn_app(self, value):
        self.warne += value

    def lvl_app(self, value):
        self.lvl += value

    def price_app(self, value):
        self.price += value

    def over_person(self):
        return {
            "name": self.name,
            "damage": self.damage,
            "warne": self.warne,
            "lvl": self.lvl,
            "price": self.price,
        }

    @staticmethod
    def from_over_person(data):
        return Person(data["name"], data["damage"], data["warne"],
                      data["lvl"], data["price"])



try:
    with open(FILE_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)
    persons = {key: Person.from_over_person(value) for key, value in data.items()}
except (FileNotFoundError, json.JSONDecodeError, KeyError):
    persons = {
        "1": Person("Chester", 25, 500, 1, 15),
        "2": Person("Triol", 12, 800, 1, 15),
        "3": Person("BOSS", 15, 400, 1, 15),
    }
    with open(FILE_JSON, "w", encoding="utf-8") as f:
        json.dump({k: p.over_person() for k, p in persons.items()},
                  f, ensure_ascii=False, indent=4)


try:
    with open(FILE_JSON_TOKEN, "r", encoding="utf-8") as f:
        token_save = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    token_save = {"token": 0}
    with open(FILE_JSON_TOKEN, "w", encoding="utf-8") as f:
        json.dump(token_save, f, ensure_ascii=False, indent=4)

token = token_save["token"]

person1 = persons.get("1") or Person("Chester", 25, 500, 1, 15)
person2 = persons.get("2") or Person("Triol", 12, 800, 1, 15)
person3 = persons.get("3") or Person("BOSS", 15, 400, 1, 15)



def save_all():
    token_save["token"] = token
    with open(FILE_JSON_TOKEN, "w", encoding="utf-8") as f:
        json.dump(token_save, f, ensure_ascii=False, indent=4)
    with open(FILE_JSON, "w", encoding="utf-8") as f:
        json.dump({k: p.over_person() for k, p in persons.items()},
                  f, ensure_ascii=False, indent=4)



while True:
    print(f"Ваши токены: {token}")
    print(f"(1) 'Урон': {person1.name} {person1.lvl}ур")
    print(f"(2) 'Здоровье': {person2.name} {person2.lvl}ур")
    vhod = input("Выбери персонажа: (1,2): ")
    print("_______________________")

    if vhod not in persons or vhod == "3":
        print("Такого персонажа нет!")
        continue
    person = persons[vhod]

    print(f"Имя: {person.name}\nУрон: {person.damage}\nЗдоровье: {person.warne}\nУровень: {person.lvl}")
    print("_______________________")
    try:
        nastojka1 = int(input("Выбери действие:\n(1) Вернуться к выбору персонажа\n(2) Улучшить персонажа\n(3) Бой\n"))
    except ValueError:
        print("Не корректно введино значение")
        continue
    if nastojka1 == 1:
        print("_______________________")
        continue

    if nastojka1 == 2:
        price = person.price
        print(f"Ваш баланс токенов: {token}")
        print(f"Улучшить с {person.lvl}ур на {person.lvl + 1}ур (Цена: {price})")
        lvl_app_nastrojka = int(input("Выбери действие:\n(1) Улучшить\n(2) Назад\n"))

        if lvl_app_nastrojka == 1:
            if token >= price:
                person.lvl += 1
                token -= price
                person.warne += 5
                person.price += 20
                save_all()
                print(f"Улучшено до: {person.lvl}")
            else:
                print("Недостаточно токенов!")
        print("_______________________")

    elif nastojka1 == 3:
        print("Загрузка боя")
        time.sleep(3)
        print("Награда за победу: 10 токенов")
        time.sleep(2)
        print(f"{person.name} {person.lvl} VS {person3.name} {person3.lvl}")
        print("_______________________________________")
        print("Начало через!")
        print("3")
        time.sleep(1)
        print("2")
        time.sleep(1)
        print("1")
        print("Бой!")
        time.sleep(1)
    else:
        print("Такого персонажа нет")

        person3.warne = 400

        while True:
            print(f"Здоровье: {person.name} [{person.warne}] --- {person3.name} [{person3.warne}] ")
            print(f"{person.name} Наносит удар!")
            person3.warne = person3.warne - person.damage
            print(f"Здоровье: {person.name} [{person.warne}] --- {person3.name} [{person3.warne}] ")
            time.sleep(2)

            if person3.warne <= 0:
                print("Загрузка данных боя.")
                time.sleep(2)
                print("______________________________________________________")
                print(f"{person3.name} Повержен. Победа")
                print("Награда: 10 токенов!")
                token += 10
                save_all()
                break

            print(f"{person3.name} Наносит удар!")
            person.warne = person.warne - person3.damage
            time.sleep(2)

            if person.warne <= 0:
                time.sleep(1)
                print("Пор..аа...")
                time.sleep(1)
                print("женеиее....")
                save_all()
                break
