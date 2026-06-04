
import unittest

from models import Weapon, Armor, Potion
from inventory import InventoryManager


class TestInventory(unittest.TestCase):

    def test_weapon_quality_bonus(self):
        sword = Weapon("Залізний меч", 1, "Рідкісний", "Меч", 100, "Критичний удар")

        self.assertEqual(sword.get_type(), "Зброя")
        self.assertEqual(sword.get_bonus_percent(), 5)
        self.assertEqual(sword.get_final_power(), 105)

    def test_armor_quality_bonus(self):
        armor = Armor("Сталевий шолом", 1, "Епічний", "Шолом", 50, "Магічний захист")

        self.assertEqual(armor.get_type(), "Броня")
        self.assertEqual(armor.get_bonus_percent(), 10)
        self.assertEqual(armor.get_final_power(), 55)

    def test_potion_mana_effect(self):
        potion = Potion("Зілля мани", 2, "Легендарний", "Мана", 100, "Відновлення мани")

        self.assertEqual(potion.get_type(), "Зілля")
        self.assertEqual(potion.get_bonus_percent(), 15)
        self.assertEqual(potion.get_final_power(), 115)

    def test_wrong_potion_effect(self):
        with self.assertRaises(ValueError):
            Potion("Погане зілля", 1, "Звичайний", "Мана", 50, "Прискорення")

    def test_wrong_weapon_effect(self):
        with self.assertRaises(ValueError):
            Weapon("Залізний меч", 1, "Звичайний", "Меч", 30, "Відновлення мани")

    def test_inventory_count(self):
        inv = InventoryManager()

        inv.add_item(Weapon("Залізний меч", 1, "Звичайний", "Меч", 30, "Без ефекту"))
        inv.add_item(Potion("Зілля мани", 3, "Рідкісний", "Мана", 50, "Відновлення мани"))

        self.assertEqual(inv.count_all_items(), 4)

    def test_inventory_total_power(self):
        inv = InventoryManager()

        inv.add_item(Weapon("Залізний меч", 1, "Звичайний", "Меч", 100, "Без ефекту"))
        inv.add_item(Armor("Сталевий шолом", 2, "Рідкісний", "Шолом", 50, "Захист від вогню"))

        self.assertEqual(inv.total_power(), 205)


if __name__ == "__main__":
    unittest.main()