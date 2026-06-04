
import random
import tkinter as tk
from tkinter import ttk, messagebox

from models import (
    Weapon,
    Armor,
    Potion,
    QUALITY_BONUSES,
    WEAPON_KINDS,
    ARMOR_KINDS,
    POTION_KINDS,
    WEAPON_EFFECTS,
    ARMOR_EFFECTS,
    POTION_EFFECTS_BY_KIND,
)

from inventory import InventoryManager


class InventoryApp:
    """Графічний інтерфейс для менеджера інвентарю гри."""

    def __init__(self, root):
        self.root = root
        self.root.title("Менеджер інвентарю гри")
        self.root.geometry("1120x620")
        self.root.minsize(1020, 570)

        self.inv = InventoryManager()

        self.item_types = ["Зброя", "Броня", "Зілля"]

        self.name_var = tk.StringVar()
        self.type_var = tk.StringVar(value="Зброя")
        self.kind_var = tk.StringVar()
        self.quality_var = tk.StringVar(value="Звичайний")
        self.qty_var = tk.StringVar(value="1")
        self.power_var = tk.StringVar(value="10")
        self.effect_var = tk.StringVar()
        self.filter_var = tk.StringVar(value="Усі")
        self.total_var = tk.StringVar()
        self.random_count_var = tk.StringVar(value="5")

        self.weapon_names = {
            "Лук": ["Дерев'яний лук", "Мисливський лук", "Драконячий лук"],
            "Меч": ["Залізний меч", "Сталевий меч", "Тіньовий меч"],
            "Спис": ["Короткий спис", "Бойовий спис", "Королівський спис"],
            "Кинджал": ["Старий кинджал", "Отруйний кинджал", "Кинджал асасина"],
            "Сокира": ["Залізна сокира", "Бойова сокира", "Кривава сокира"],
        }

        self.armor_names = {
            "Шолом": ["Залізний шолом", "Сталевий шолом", "Шолом лицаря"],
            "Нагрудник": ["Шкіряний нагрудник", "Сталевий нагрудник", "Драконячий нагрудник"],
            "Поножі": ["Залізні поножі", "Сталеві поножі", "Поножі варвара"],
            "Ботинки": ["Шкіряні ботинки", "Залізні ботинки", "Ботинки мандрівника"],
        }

        self.potion_names = {
            "Здоров'я": ["Мале зілля здоров'я", "Зілля лікування", "Велике зілля здоров'я"],
            "Мана": ["Мале зілля мани", "Зілля відновлення мани", "Велике зілля мани"],
            "Швидкість": ["Зілля швидкості", "Зілля прискорення", "Еліксир швидкості"],
            "Сила": ["Зілля сили", "Бойовий еліксир", "Еліксир могутності"],
            "Захист": ["Зілля захисту", "Кам'яний еліксир", "Еліксир броні"],
        }

        self.create_widgets()
        self.update_form_by_type()
        self.refresh_table()

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill="both", expand=True)

        form_frame = ttk.LabelFrame(main_frame, text="Додавання предмета", padding=10)
        form_frame.pack(side="left", fill="y", padx=(0, 10))

        table_frame = ttk.LabelFrame(main_frame, text="Інвентар", padding=10)
        table_frame.pack(side="right", fill="both", expand=True)

        ttk.Label(form_frame, text="Назва:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Entry(form_frame, textvariable=self.name_var, width=28).grid(
            row=0, column=1, pady=4
        )

        ttk.Label(form_frame, text="Тип предмета:").grid(row=1, column=0, sticky="w", pady=4)
        type_box = ttk.Combobox(
            form_frame,
            textvariable=self.type_var,
            values=self.item_types,
            state="readonly",
            width=25,
        )
        type_box.grid(row=1, column=1, pady=4)
        type_box.bind("<<ComboboxSelected>>", self.update_form_by_type)

        self.kind_label = ttk.Label(form_frame, text="Категорія:")
        self.kind_label.grid(row=2, column=0, sticky="w", pady=4)

        self.kind_box = ttk.Combobox(
            form_frame,
            textvariable=self.kind_var,
            state="readonly",
            width=25,
        )
        self.kind_box.grid(row=2, column=1, pady=4)
        self.kind_box.bind("<<ComboboxSelected>>", self.update_effect_by_kind)

        ttk.Label(form_frame, text="Якість:").grid(row=3, column=0, sticky="w", pady=4)
        quality_box = ttk.Combobox(
            form_frame,
            textvariable=self.quality_var,
            values=list(QUALITY_BONUSES.keys()),
            state="readonly",
            width=25,
        )
        quality_box.grid(row=3, column=1, pady=4)

        ttk.Label(form_frame, text="Кількість:").grid(row=4, column=0, sticky="w", pady=4)
        ttk.Entry(form_frame, textvariable=self.qty_var, width=28).grid(
            row=4, column=1, pady=4
        )

        self.power_label = ttk.Label(form_frame, text="Показник:")
        self.power_label.grid(row=5, column=0, sticky="w", pady=4)

        ttk.Entry(form_frame, textvariable=self.power_var, width=28).grid(
            row=5, column=1, pady=4
        )

        ttk.Label(form_frame, text="Ефект:").grid(row=6, column=0, sticky="w", pady=4)
        self.effect_box = ttk.Combobox(
            form_frame,
            textvariable=self.effect_var,
            state="readonly",
            width=25,
        )
        self.effect_box.grid(row=6, column=1, pady=4)

        ttk.Button(form_frame, text="Додати", command=self.add_item).grid(
            row=7, column=0, columnspan=2, sticky="ew", pady=(12, 4)
        )

        ttk.Label(form_frame, text="К-сть випадкових:").grid(
            row=8, column=0, sticky="w", pady=4
        )
        ttk.Spinbox(
            form_frame,
            from_=1,
            to=100,
            textvariable=self.random_count_var,
            width=26,
        ).grid(row=8, column=1, pady=4)

        ttk.Button(
            form_frame,
            text="Згенерувати випадкові предмети",
            command=self.add_random_items,
        ).grid(row=9, column=0, columnspan=2, sticky="ew", pady=4)

        ttk.Button(form_frame, text="Очистити поля", command=self.clear_form).grid(
            row=10, column=0, columnspan=2, sticky="ew", pady=4
        )

        ttk.Separator(form_frame).grid(
            row=11, column=0, columnspan=2, sticky="ew", pady=12
        )

        ttk.Label(form_frame, text="Фільтр:").grid(row=12, column=0, sticky="w", pady=4)
        filter_box = ttk.Combobox(
            form_frame,
            textvariable=self.filter_var,
            values=["Усі", "Зброя", "Броня", "Зілля"],
            state="readonly",
            width=25,
        )
        filter_box.grid(row=12, column=1, pady=4)
        filter_box.bind("<<ComboboxSelected>>", self.refresh_table)

        ttk.Button(form_frame, text="Видалити вибране", command=self.delete_selected).grid(
            row=13, column=0, columnspan=2, sticky="ew", pady=(12, 4)
        )

        ttk.Button(form_frame, text="Очистити інвентар", command=self.clear_inventory).grid(
            row=14, column=0, columnspan=2, sticky="ew", pady=4
        )

        columns = (
            "type",
            "name",
            "kind",
            "quality",
            "bonus",
            "qty",
            "power",
            "final_power",
            "effect",
        )

        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=16)

        self.tree.heading("type", text="Тип")
        self.tree.heading("name", text="Назва")
        self.tree.heading("kind", text="Категорія")
        self.tree.heading("quality", text="Якість")
        self.tree.heading("bonus", text="Бонус")
        self.tree.heading("qty", text="К-сть")
        self.tree.heading("power", text="Показник")
        self.tree.heading("final_power", text="З бонусом")
        self.tree.heading("effect", text="Ефект")

        self.tree.column("type", width=80, anchor="center")
        self.tree.column("name", width=180)
        self.tree.column("kind", width=100, anchor="center")
        self.tree.column("quality", width=100, anchor="center")
        self.tree.column("bonus", width=70, anchor="center")
        self.tree.column("qty", width=60, anchor="center")
        self.tree.column("power", width=80, anchor="center")
        self.tree.column("final_power", width=90, anchor="center")
        self.tree.column("effect", width=180)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.bind("<<TreeviewSelect>>", self.show_selected_info)

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.info_text = tk.Text(table_frame, height=8, wrap="word")
        self.info_text.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        self.info_text.config(state="disabled")

        ttk.Label(table_frame, textvariable=self.total_var).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

    def update_form_by_type(self, event=None):
        item_type = self.type_var.get()

        if item_type == "Зброя":
            self.kind_label.config(text="Тип зброї:")
            self.kind_box.config(values=WEAPON_KINDS)
            self.kind_var.set(WEAPON_KINDS[0])
            self.power_label.config(text="Урон:")

        elif item_type == "Броня":
            self.kind_label.config(text="Тип броні:")
            self.kind_box.config(values=ARMOR_KINDS)
            self.kind_var.set(ARMOR_KINDS[0])
            self.power_label.config(text="Захист:")

        else:
            self.kind_label.config(text="Тип зілля:")
            self.kind_box.config(values=POTION_KINDS)
            self.kind_var.set(POTION_KINDS[0])
            self.power_label.config(text="Відновлення здоров'я:")

        self.update_effect_by_kind()

    def update_effect_by_kind(self, event=None):
        item_type = self.type_var.get()
        kind = self.kind_var.get()

        if item_type == "Зброя":
            self.effect_box.config(values=WEAPON_EFFECTS)
            self.effect_var.set(WEAPON_EFFECTS[0])
            self.power_label.config(text="Урон:")

        elif item_type == "Броня":
            self.effect_box.config(values=ARMOR_EFFECTS)
            self.effect_var.set(ARMOR_EFFECTS[0])
            self.power_label.config(text="Захист:")

        else:
            effects = POTION_EFFECTS_BY_KIND[kind]
            self.effect_box.config(values=effects)
            self.effect_var.set(effects[0])

            if kind == "Здоров'я":
                self.power_label.config(text="Відновлення здоров'я:")
            elif kind == "Мана":
                self.power_label.config(text="Відновлення мани:")
            elif kind == "Швидкість":
                self.power_label.config(text="Бонус швидкості:")
            elif kind == "Сила":
                self.power_label.config(text="Бонус сили:")
            elif kind == "Захист":
                self.power_label.config(text="Бонус захисту:")

    def add_item(self):
        try:
            name = self.name_var.get().strip()
            item_type = self.type_var.get()
            item_kind = self.kind_var.get()
            quality = self.quality_var.get()
            qty = int(self.qty_var.get())
            power = int(self.power_var.get())
            effect = self.effect_var.get()

            if item_type == "Зброя":
                item = Weapon(name, qty, quality, item_kind, power, effect)
            elif item_type == "Броня":
                item = Armor(name, qty, quality, item_kind, power, effect)
            else:
                item = Potion(name, qty, quality, item_kind, power, effect)

            self.inv.add_item(item)
            self.clear_form()
            self.refresh_table()

        except ValueError as error:
            messagebox.showerror("Помилка", str(error))

    def add_random_items(self):
        try:
            count = int(self.random_count_var.get())

            if count <= 0:
                raise ValueError("Кількість випадкових предметів повинна бути більшою за 0")
            if count > 100:
                raise ValueError("Не можна генерувати більше 100 предметів за раз")

            qualities = list(QUALITY_BONUSES.keys())

            for i in range(count):
                item_type = random.choice(self.item_types)
                quality = random.choice(qualities)
                qty = random.randint(1, 5)

                if item_type == "Зброя":
                    kind = random.choice(WEAPON_KINDS)
                    name = random.choice(self.weapon_names[kind])
                    damage = random.randint(10, 80)
                    effect = random.choice(WEAPON_EFFECTS)
                    item = Weapon(name, qty, quality, kind, damage, effect)

                elif item_type == "Броня":
                    kind = random.choice(ARMOR_KINDS)
                    name = random.choice(self.armor_names[kind])
                    defense = random.randint(5, 70)
                    effect = random.choice(ARMOR_EFFECTS)
                    item = Armor(name, qty, quality, kind, defense, effect)

                else:
                    kind = random.choice(POTION_KINDS)
                    name = random.choice(self.potion_names[kind])
                    power = random.randint(10, 100)
                    effect = POTION_EFFECTS_BY_KIND[kind][0]
                    item = Potion(name, qty, quality, kind, power, effect)

                self.inv.add_item(item)

            self.refresh_table()

        except ValueError as error:
            messagebox.showerror("Помилка", str(error))

    def clear_form(self):
        self.name_var.set("")
        self.qty_var.set("1")
        self.power_var.set("10")
        self.quality_var.set("Звичайний")
        self.update_form_by_type()

    def refresh_table(self, event=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        selected_type = self.filter_var.get()

        for index, item in enumerate(self.inv.items):
            if selected_type != "Усі" and item.get_type() != selected_type:
                continue

            self.tree.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    item.get_type(),
                    item.name,
                    item.item_kind,
                    item.quality,
                    f"+{item.get_bonus_percent()}%",
                    item.quantity,
                    item.get_power(),
                    f"{item.get_final_power():.2f}",
                    item.get_effect(),
                ),
            )

        self.total_var.set(
            f"Всього предметів: {self.inv.count_all_items()} | "
            f"Сумарний показник інвентарю: {self.inv.total_power():.2f}"
        )

        self.set_info_text("Виберіть предмет у таблиці, щоб побачити детальну інформацію.")

    def show_selected_info(self, event=None):
        selected = self.tree.selection()

        if not selected:
            return

        index = int(selected[0])
        item = self.inv.items[index]
        self.set_info_text(item.get_info())

    def set_info_text(self, text):
        self.info_text.config(state="normal")
        self.info_text.delete("1.0", "end")
        self.info_text.insert("1.0", text)
        self.info_text.config(state="disabled")

    def delete_selected(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Увага", "Спочатку виберіть предмет у таблиці")
            return

        index = int(selected[0])
        self.inv.remove_item(index)
        self.refresh_table()

    def clear_inventory(self):
        answer = messagebox.askyesno("Підтвердження", "Очистити весь інвентар?")

        if answer:
            self.inv.clear()
            self.refresh_table()


def main():
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()