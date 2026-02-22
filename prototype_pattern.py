import copy


class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage


class Character:
    def __init__(self, name, hp, strength):
        self.name = name
        self.hp = hp
        self.strength = strength
        self.weapon = None
        self.skills = []

    def clone(self):
        # Глубокое копирование всех вложенных объектов
        return copy.deepcopy(self)

    def __str__(self):
        weapon_name = self.weapon.name if self.weapon else "Кулаки"
        return f"Персонаж: {self.name}, HP: {self.hp}, Оружие: {weapon_name}"


# Тестирование
if __name__ == "__main__":
    # Создаем шаблон
    knight_template = Character("Рыцарь", 100, 20)
    knight_template.weapon = Weapon("Меч", 15)

    # Клонируем и модифицируем
    dark_knight = knight_template.clone()
    dark_knight.name = "Темный Рыцарь"
    dark_knight.weapon.damage = 50

    print(knight_template)
    print(dark_knight)