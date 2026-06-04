
class InventoryManager:
    """Клас для роботи з інвентарем гри."""

    def __init__(self):
        self.items = []

    def add_item(self, item):
        """Додає предмет в інвентар."""
        self.items.append(item)

    def remove_item(self, index):
        """Видаляє предмет за номером у списку."""
        if 0 <= index < len(self.items):
            del self.items[index]

    def clear(self):
        """Очищає інвентар."""
        self.items.clear()

    def count_all_items(self):
        """Повертає загальну кількість предметів."""
        total = 0

        for item in self.items:
            total += item.quantity

        return total

    def total_power(self):
        """Повертає сумарну силу всіх предметів з урахуванням якості."""
        total = 0

        for item in self.items:
            total += item.get_final_power() * item.quantity

        return total

    def get_items_by_type(self, item_type):
        """Повертає предмети вибраного типу."""
        if item_type == "All":
            return self.items

        result = []

        for item in self.items:
            if item.get_type() == item_type:
                result.append(item)

        return result