
QUALITY_BONUSES = {
    "Звичайний": 0,
    "Рідкісний": 5,
    "Епічний": 10,
    "Легендарний": 15,
    "Міфічний": 20,
}

WEAPON_KINDS = ["Лук", "Меч", "Спис", "Кинджал", "Сокира"]

ARMOR_KINDS = ["Шолом", "Нагрудник", "Поножі", "Ботинки"]

POTION_KINDS = ["Здоров'я", "Мана", "Швидкість", "Сила", "Захист"]

WEAPON_EFFECTS = [
    "Без ефекту",
    "Вогняний урон",
    "Крижане сповільнення",
    "Отруєння",
    "Критичний удар",
]

ARMOR_EFFECTS = [
    "Без ефекту",
    "Захист від вогню",
    "Захист від льоду",
    "Магічний захист",
    "Зменшення урону",
]

POTION_EFFECTS_BY_KIND = {
    "Здоров'я": ["Відновлення здоров'я"],
    "Мана": ["Відновлення мани"],
    "Швидкість": ["Прискорення"],
    "Сила": ["Збільшення сили"],
    "Захист": ["Тимчасовий захист"],
}


class Item:
    """Базовий клас для будь-якого предмета інвентарю."""

    def __init__(self, name, quantity, quality, item_kind):
        if name == "":
            raise ValueError("Назва предмета не може бути порожньою")
        if quantity <= 0:
            raise ValueError("Кількість повинна бути більшою за 0")
        if quality not in QUALITY_BONUSES:
            raise ValueError("Невідома якість предмета")
        if item_kind == "":
            raise ValueError("Категорія предмета не може бути порожньою")

        self.name = name
        self.quantity = quantity
        self.quality = quality
        self.item_kind = item_kind

    def get_type(self):
        return "Предмет"

    def get_power_name(self):
        return "Показник"

    def get_power(self):
        return 0

    def get_effect(self):
        return "Без ефекту"

    def get_bonus_percent(self):
        return QUALITY_BONUSES[self.quality]

    def get_final_power(self):
        bonus = self.get_bonus_percent()
        return self.get_power() + self.get_power() * bonus / 100

    def get_info(self):
        return (
            f"Тип предмета: {self.get_type()}\n"
            f"Назва: {self.name}\n"
            f"Кількість: {self.quantity}\n"
            f"Категорія: {self.item_kind}\n"
            f"Якість: {self.quality}\n"
            f"Бонус якості: +{self.get_bonus_percent()}%\n"
            f"{self.get_power_name()}: {self.get_power()}\n"
            f"{self.get_power_name()} з бонусом: {self.get_final_power():.2f}\n"
            f"Ефект: {self.get_effect()}"
        )


class Weapon(Item):
    """Клас для зброї."""

    def __init__(self, name, quantity, quality, item_kind, damage, effect):
        if item_kind not in WEAPON_KINDS:
            raise ValueError("Невідомий тип зброї")
        if effect not in WEAPON_EFFECTS:
            raise ValueError("Невідомий ефект зброї")
        if damage < 0:
            raise ValueError("Урон не може бути від'ємним")

        super().__init__(name, quantity, quality, item_kind)
        self.damage = damage
        self.effect = effect

    def get_type(self):
        return "Зброя"

    def get_power_name(self):
        return "Урон"

    def get_power(self):
        return self.damage

    def get_effect(self):
        return self.effect


class Armor(Item):
    """Клас для броні."""

    def __init__(self, name, quantity, quality, item_kind, defense, effect):
        if item_kind not in ARMOR_KINDS:
            raise ValueError("Невідомий тип броні")
        if effect not in ARMOR_EFFECTS:
            raise ValueError("Невідомий ефект броні")
        if defense < 0:
            raise ValueError("Захист не може бути від'ємним")

        super().__init__(name, quantity, quality, item_kind)
        self.defense = defense
        self.effect = effect

    def get_type(self):
        return "Броня"

    def get_power_name(self):
        return "Захист"

    def get_power(self):
        return self.defense

    def get_effect(self):
        return self.effect


class Potion(Item):
    """Клас для зілля."""

    def __init__(self, name, quantity, quality, item_kind, power, effect):
        if item_kind not in POTION_KINDS:
            raise ValueError("Невідомий тип зілля")
        if effect not in POTION_EFFECTS_BY_KIND[item_kind]:
            raise ValueError("Ефект зілля не відповідає його типу")
        if power < 0:
            raise ValueError("Показник зілля не може бути від'ємним")

        super().__init__(name, quantity, quality, item_kind)
        self.power = power
        self.effect = effect

    def get_type(self):
        return "Зілля"

    def get_power_name(self):
        if self.item_kind == "Здоров'я":
            return "Відновлення здоров'я"
        if self.item_kind == "Мана":
            return "Відновлення мани"
        if self.item_kind == "Швидкість":
            return "Бонус швидкості"
        if self.item_kind == "Сила":
            return "Бонус сили"
        if self.item_kind == "Захист":
            return "Бонус захисту"
        return "Показник"

    def get_power(self):
        return self.power

    def get_effect(self):
        return self.effect