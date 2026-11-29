import tkinter as tk
from tkinter import ttk, messagebox

import json
import math
import random
import uuid

from pathlib import Path
from faker import Faker

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


WINDOW_COLOR = "#EAF4F6"
PANEL_COLOR = "#F8FCFC"
BUTTON_COLOR = "#DCEEF2"
ADD_COLOR = "#5B9E91"
EDIT_COLOR = "#A7CFC4"
DELETE_COLOR = "#D99090"
STATS_COLOR = "#6F9FB0"

TEXT_COLOR = "#274C4B"
BORDER_COLOR = "#82B3A8"
WHITE_COLOR = "#FFFFFF"

FONT = ("TkDefaultFont", 10)
TITLE_FONT = ("TkDefaultFont", 19, "bold")
BUTTON_FONT = ("TkDefaultFont", 10)


class PatientRecords:

    def __init__(self, root):

        self.root = root

        self.root.title("Учёт пациентов")
        self.root.geometry("1150x700")
        self.root.minsize(950, 580)
        self.root.configure(bg=WINDOW_COLOR)

        self.data_file = Path(__file__).resolve().parent / "patients.json"

        self.patients = []

        self.create_interface()
        self.load_patients()


    def create_interface(self):

        title = tk.Label(
            self.root,
            text="УЧЁТ ПАЦИЕНТОВ",
            font=TITLE_FONT,
            bg=WINDOW_COLOR,
            fg=TEXT_COLOR
        )

        title.pack(pady=(20, 15))

        toolbar = tk.Frame(
            self.root,
            bg=WINDOW_COLOR
        )

        toolbar.pack(pady=10)

        self.create_button(
            toolbar,
            "Добавить пациента",
            self.add_patient,
            ADD_COLOR,
            WHITE_COLOR
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "Редактировать",
            self.edit_patient,
            EDIT_COLOR
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "Удалить",
            self.delete_patient,
            DELETE_COLOR
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "Статистика",
            self.show_statistics,
            STATS_COLOR,
            WHITE_COLOR
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "Обновить данные",
            self.reload_from_json,
            BUTTON_COLOR
        ).pack(side="left", padx=4)

        table_frame = tk.Frame(
            self.root,
            bg=PANEL_COLOR,
            padx=10,
            pady=10
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Patients.Treeview",
            background=PANEL_COLOR,
            foreground=TEXT_COLOR,
            rowheight=32,
            font=FONT,
            fieldbackground=PANEL_COLOR
        )

        style.configure(
            "Patients.Treeview.Heading",
            background=EDIT_COLOR,
            foreground=TEXT_COLOR,
            font=("TkDefaultFont", 10, "bold")
        )

        style.map(
            "Patients.Treeview",
            background=[("selected", ADD_COLOR)],
            foreground=[("selected", WHITE_COLOR)]
        )

        columns = (
            "fio",
            "age",
            "sex",
            "height",
            "weight",
            "bmi"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Patients.Treeview"
        )

        self.table.heading("fio", text="ФИО")
        self.table.heading("age", text="Возраст")
        self.table.heading("sex", text="Пол")
        self.table.heading("height", text="Рост (см)")
        self.table.heading("weight", text="Вес (кг)")
        self.table.heading("bmi", text="ИМТ")

        self.table.column("fio", width=300, anchor="w")
        self.table.column("age", width=100, anchor="center")
        self.table.column("sex", width=150, anchor="center")
        self.table.column("height", width=130, anchor="center")
        self.table.column("weight", width=130, anchor="center")
        self.table.column("bmi", width=100, anchor="center")

        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.table.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar_y.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        scrollbar_x.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.table.tag_configure(
            "even",
            background=PANEL_COLOR
        )

        self.table.tag_configure(
            "odd",
            background="#EAF3F1"
        )

        self.count_label = tk.Label(
            self.root,
            text="Всего пациентов: 0",
            font=FONT,
            bg=WINDOW_COLOR,
            fg=TEXT_COLOR
        )

        self.count_label.pack(pady=(0, 15))


    def create_button(
        self,
        parent,
        text,
        command,
        color,
        text_color=TEXT_COLOR
    ):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=BUTTON_FONT,
            bg=color,
            fg=text_color,
            activebackground=color,
            activeforeground=text_color,
            bd=0,
            relief="flat",
            padx=12,
            pady=9,
            cursor="hand2"
        )

        return button


    def is_valid_fio(self, fio):

        words = fio.split()

        if len(words) < 2 or len(words) > 3:
            return False

        for word in words:

            cleaned_word = (
                word.replace("-", "")
                .replace("'", "")
                .replace("’", "")
            )

            if not cleaned_word.isalpha():
                return False

        return True


    def generate_demo_patients(self):

        fake = Faker("ru_RU")

        patients = []

        for i in range(100):

            sex = random.choice(["Мужской", "Женский"])

            if sex == "Мужской":

                fio = (
                    fake.last_name_male()
                    + " "
                    + fake.first_name_male()
                )

                height = round(random.uniform(160, 195), 1)
                weight = round(random.uniform(55, 115), 1)

            else:

                fio = (
                    fake.last_name_female()
                    + " "
                    + fake.first_name_female()
                )

                height = round(random.uniform(150, 180), 1)
                weight = round(random.uniform(45, 100), 1)

            age = random.randint(18, 90)

            bmi = round(weight / (height / 100) ** 2, 1)

            patient = {
                "id": str(uuid.uuid4()),
                "fio": fio,
                "age": age,
                "sex": sex,
                "height_cm": height,
                "weight_kg": weight,
                "bmi": bmi
            }

            patients.append(patient)

        return patients


    def save_patients(self):

        try:

            with open(
                self.data_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.patients,
                    file,
                    ensure_ascii=False,
                    indent=4,
                    allow_nan=False
                )

            return True

        except (OSError, TypeError, ValueError) as error:

            messagebox.showerror(
                "Ошибка сохранения",
                f"Не удалось сохранить данные:\n{error}",
                parent=self.root
            )

            return False


    def read_patients(self):

        patients = []

        used_ids = set()

        required_fields = {
            "id",
            "fio",
            "age",
            "sex",
            "height_cm",
            "weight_kg"
        }

        with open(
            self.data_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):

            raise ValueError(
                "В JSON должен находиться список пациентов."
            )

        for row_number, row in enumerate(data, start=1):

            if not isinstance(row, dict):

                raise ValueError(
                    f"Запись {row_number} должна быть объектом."
                )

            if not required_fields.issubset(row.keys()):

                raise ValueError(
                    f"В записи {row_number} отсутствуют необходимые поля."
                )

            fio = row["fio"].strip()

            if not self.is_valid_fio(fio):

                raise ValueError(
                    f"Запись {row_number}: неправильный формат ФИО."
                )

            try:

                age_value = float(row["age"])

                if not age_value.is_integer():
                    raise ValueError

                age = int(age_value)

                height = float(
                    str(row["height_cm"]).replace(",", ".")
                )

                weight = float(
                    str(row["weight_kg"]).replace(",", ".")
                )

            except (ValueError, TypeError):

                raise ValueError(
                    f"Запись {row_number}: неправильный формат чисел."
                )

            if age < 0 or age > 110:

                raise ValueError(
                    f"Запись {row_number}: возраст должен быть от 0 до 110."
                )

            if row["sex"] not in ["Мужской", "Женский"]:

                raise ValueError(
                    f"Запись {row_number}: неправильное значение пола."
                )

            if (
                not math.isfinite(height)
                or not math.isfinite(weight)
                or height <= 0
                or weight <= 0
            ):

                raise ValueError(
                    f"Запись {row_number}: рост и вес должны быть положительными числами."
                )

            try:

                bmi = weight / (height / 100) ** 2

            except (ZeroDivisionError, OverflowError):

                raise ValueError(
                    f"Запись {row_number}: не удалось рассчитать ИМТ."
                )

            if not math.isfinite(bmi) or bmi <= 0:

                raise ValueError(
                    f"Запись {row_number}: не удалось рассчитать ИМТ."
                )

            patient_id = str(row["id"]).strip()

            if not patient_id or patient_id in used_ids:

                raise ValueError(
                    f"Запись {row_number}: отсутствует или повторяется ID пациента."
                )

            used_ids.add(patient_id)

            patient = {
                "id": patient_id,
                "fio": fio,
                "age": age,
                "sex": row["sex"],
                "height_cm": height,
                "weight_kg": weight,
                "bmi": round(bmi, 1)
            }

            patients.append(patient)

        return patients


    def load_patients(self):

        if not self.data_file.exists():

            self.patients = self.generate_demo_patients()

            self.save_patients()

        else:

            try:

                self.patients = self.read_patients()

            except (OSError, ValueError, TypeError, KeyError) as error:

                messagebox.showerror(
                    "Ошибка загрузки",
                    f"Не удалось загрузить пациентов:\n{error}",
                    parent=self.root
                )

        self.refresh_table()


    def reload_from_json(self):

        if not self.data_file.exists():

            messagebox.showerror(
                "Ошибка",
                "Файл patients.json не найден!",
                parent=self.root
            )

            return

        try:

            patients = self.read_patients()

            self.patients = patients

            self.refresh_table()

        except (OSError, ValueError, TypeError, KeyError) as error:

            messagebox.showerror(
                "Ошибка загрузки",
                f"Не удалось обновить данные:\n{error}",
                parent=self.root
            )


    def refresh_table(self):

        for item in self.table.get_children():

            self.table.delete(item)

        for index, patient in enumerate(self.patients):

            tag = "even" if index % 2 == 0 else "odd"

            self.table.insert(
                "",
                "end",
                iid=patient["id"],
                values=(
                    patient["fio"],
                    patient["age"],
                    patient["sex"],
                    patient["height_cm"],
                    patient["weight_kg"],
                    patient["bmi"]
                ),
                tags=(tag,)
            )

        self.count_label.config(
            text=f"Всего пациентов: {len(self.patients)}"
        )


    def open_patient_form(self, patient=None):

        form = tk.Toplevel(self.root)

        if patient is None:
            form.title("Добавление пациента")
        else:
            form.title("Редактирование пациента")

        form.geometry("440x450")
        form.resizable(False, False)
        form.configure(bg=WINDOW_COLOR)

        form.transient(self.root)
        form.grab_set()

        form.grid_columnconfigure(1, weight=1)

        title_text = (
            "Новый пациент"
            if patient is None
            else "Данные пациента"
        )

        title = tk.Label(
            form,
            text=title_text,
            font=TITLE_FONT,
            bg=WINDOW_COLOR,
            fg=TEXT_COLOR
        )

        title.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=20
        )

        labels = [
            "ФИО:",
            "Возраст:",
            "Пол:",
            "Рост (см):",
            "Вес (кг):"
        ]

        for i, label_text in enumerate(labels, start=1):

            label = tk.Label(
                form,
                text=label_text,
                font=FONT,
                bg=WINDOW_COLOR,
                fg=TEXT_COLOR
            )

            label.grid(
                row=i,
                column=0,
                padx=15,
                pady=10,
                sticky="w"
            )

        fio_entry = tk.Entry(form, font=FONT)

        fio_entry.grid(
            row=1,
            column=1,
            padx=15,
            pady=10,
            sticky="ew"
        )

        age_entry = tk.Entry(form, font=FONT)

        age_entry.grid(
            row=2,
            column=1,
            padx=15,
            pady=10,
            sticky="ew"
        )

        sex_var = tk.StringVar()

        sex_combo = ttk.Combobox(
            form,
            textvariable=sex_var,
            values=["Мужской", "Женский"],
            state="readonly",
            font=FONT
        )

        sex_combo.grid(
            row=3,
            column=1,
            padx=15,
            pady=10,
            sticky="ew"
        )

        height_entry = tk.Entry(form, font=FONT)

        height_entry.grid(
            row=4,
            column=1,
            padx=15,
            pady=10,
            sticky="ew"
        )

        weight_entry = tk.Entry(form, font=FONT)

        weight_entry.grid(
            row=5,
            column=1,
            padx=15,
            pady=10,
            sticky="ew"
        )

        if patient is not None:

            fio_entry.insert(0, patient["fio"])
            age_entry.insert(0, patient["age"])
            sex_var.set(patient["sex"])
            height_entry.insert(0, patient["height_cm"])
            weight_entry.insert(0, patient["weight_kg"])

        save_button = self.create_button(
            form,
            "Сохранить",
            lambda: self.save_patient(
                form,
                fio_entry,
                age_entry,
                sex_var,
                height_entry,
                weight_entry,
                patient
            ),
            ADD_COLOR,
            WHITE_COLOR
        )

        save_button.grid(
            row=6,
            column=0,
            columnspan=2,
            pady=(20, 10)
        )

        cancel_button = self.create_button(
            form,
            "Отмена",
            form.destroy,
            BUTTON_COLOR
        )

        cancel_button.grid(
            row=7,
            column=0,
            columnspan=2,
            pady=5
        )

        fio_entry.focus_set()


    def save_patient(
        self,
        form,
        fio_entry,
        age_entry,
        sex_var,
        height_entry,
        weight_entry,
        old_patient
    ):

        fio = fio_entry.get().strip()
        age_text = age_entry.get().strip()
        sex = sex_var.get()
        height_text = height_entry.get().strip()
        weight_text = weight_entry.get().strip()

        if not self.is_valid_fio(fio):

            messagebox.showerror(
                "Ошибка",
                "Введите ФИО из двух или трёх слов!",
                parent=form
            )

            return

        try:

            age_value = float(age_text)

            if not age_value.is_integer():
                raise ValueError

            age = int(age_value)

        except ValueError:

            messagebox.showerror(
                "Ошибка",
                "Возраст должен быть целым числом!",
                parent=form
            )

            return

        if age < 0 or age > 110:

            messagebox.showerror(
                "Ошибка",
                "Возраст должен быть от 0 до 110 лет!",
                parent=form
            )

            return

        if sex not in ["Мужской", "Женский"]:

            messagebox.showerror(
                "Ошибка",
                "Выберите пол пациента!",
                parent=form
            )

            return

        try:

            height = float(height_text.replace(",", "."))
            weight = float(weight_text.replace(",", "."))

        except ValueError:

            messagebox.showerror(
                "Ошибка",
                "Рост и вес должны быть числами!",
                parent=form
            )

            return

        if (
            not math.isfinite(height)
            or not math.isfinite(weight)
            or height <= 0
            or weight <= 0
        ):

            messagebox.showerror(
                "Ошибка",
                "Рост и вес должны быть положительными числами!",
                parent=form
            )

            return

        height = round(height, 1)
        weight = round(weight, 1)

        try:

            bmi = round(weight / (height / 100) ** 2, 1)

        except (ZeroDivisionError, OverflowError):

            messagebox.showerror(
                "Ошибка",
                "Не удалось рассчитать ИМТ для указанных значений!",
                parent=form
            )

            return

        if not math.isfinite(bmi) or bmi <= 0:

            messagebox.showerror(
                "Ошибка",
                "Не удалось рассчитать ИМТ для указанных значений!",
                parent=form
            )

            return

        new_patient = {
            "id": (
                old_patient["id"]
                if old_patient is not None
                else str(uuid.uuid4())
            ),
            "fio": fio,
            "age": age,
            "sex": sex,
            "height_cm": height,
            "weight_kg": weight,
            "bmi": bmi
        }

        previous_patients = self.patients.copy()

        if old_patient is None:

            self.patients.append(new_patient)

        else:

            for index in range(len(self.patients)):

                if self.patients[index]["id"] == old_patient["id"]:

                    self.patients[index] = new_patient

                    break

        if self.save_patients():

            self.refresh_table()
            form.destroy()

        else:

            self.patients = previous_patients


    def add_patient(self):

        self.open_patient_form()


    def get_selected_patient(self):

        selected = self.table.selection()

        if not selected:

            messagebox.showwarning(
                "Внимание",
                "Сначала выберите пациента в таблице!",
                parent=self.root
            )

            return None

        patient_id = selected[0]

        for patient in self.patients:

            if patient["id"] == patient_id:

                return patient

        return None


    def edit_patient(self):

        patient = self.get_selected_patient()

        if patient is None:
            return

        self.open_patient_form(patient)


    def delete_patient(self):

        patient = self.get_selected_patient()

        if patient is None:
            return

        answer = messagebox.askyesno(
            "Удаление пациента",
            f"Вы действительно хотите удалить пациента:\n{patient['fio']}?",
            parent=self.root
        )

        if answer:

            previous_patients = self.patients.copy()

            self.patients.remove(patient)

            if self.save_patients():

                self.refresh_table()

            else:

                self.patients = previous_patients


    def show_statistics(self):

        if not self.patients:

            messagebox.showinfo(
                "Статистика",
                "Нет данных для построения графиков!",
                parent=self.root
            )

            return

        window = tk.Toplevel(self.root)

        window.title("Статистика пациентов")
        window.geometry("1150x850")
        window.minsize(850, 650)
        window.configure(bg=WINDOW_COLOR)

        figure = Figure(
            figsize=(12, 8),
            dpi=100,
            facecolor=WINDOW_COLOR
        )

        axes = figure.subplots(2, 2)

        for axis in axes.flat:

            axis.set_facecolor(PANEL_COLOR)
            axis.tick_params(colors=TEXT_COLOR)
            axis.grid(
                axis="y",
                color=BORDER_COLOR,
                alpha=0.3
            )
            axis.set_axisbelow(True)

        figure.suptitle(
            "Сводная статистика пациентов",
            fontsize=17,
            fontweight="bold",
            color=TEXT_COLOR
        )

        ages = [
            patient["age"]
            for patient in self.patients
        ]

        bmis = [
            patient["bmi"]
            for patient in self.patients
        ]

        sexes = [
            patient["sex"]
            for patient in self.patients
        ]

        gender_labels = ["Мужской", "Женский"]

        gender_values = [
            sexes.count("Мужской"),
            sexes.count("Женский")
        ]

        bars = axes[0, 0].bar(
            gender_labels,
            gender_values,
            color=["#6F9FB0", "#5B9E91"],
            width=0.55
        )

        axes[0, 0].set_title(
            "Распределение пациентов по полу",
            color=TEXT_COLOR,
            fontweight="bold"
        )

        axes[0, 0].set_ylabel(
            "Количество пациентов",
            color=TEXT_COLOR
        )

        axes[0, 0].set_ylim(bottom=0)

        for bar in bars:

            axes[0, 0].text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                str(int(bar.get_height())),
                ha="center",
                va="bottom",
                color=TEXT_COLOR
            )

        axes[0, 1].hist(
            ages,
            bins=range(0, 111, 10),
            color="#6F9FB0",
            edgecolor=WHITE_COLOR
        )

        axes[0, 1].set_title(
            "Распределение пациентов по возрасту",
            color=TEXT_COLOR,
            fontweight="bold"
        )

        axes[0, 1].set_xlabel(
            "Возраст, лет",
            color=TEXT_COLOR
        )

        axes[0, 1].set_ylabel(
            "Количество пациентов",
            color=TEXT_COLOR
        )

        axes[0, 1].set_xticks(range(0, 111, 10))

        bmi_male = [
            patient["bmi"]
            for patient in self.patients
            if patient["sex"] == "Мужской"
        ]

        bmi_female = [
            patient["bmi"]
            for patient in self.patients
            if patient["sex"] == "Женский"
        ]

        box_data = []
        box_labels = []
        box_colors = []

        if bmi_male:

            box_data.append(bmi_male)
            box_labels.append("Мужчины")
            box_colors.append("#6F9FB0")

        if bmi_female:

            box_data.append(bmi_female)
            box_labels.append("Женщины")
            box_colors.append("#5B9E91")

        boxplot = axes[1, 0].boxplot(
            box_data,
            patch_artist=True
        )

        for box, color in zip(boxplot["boxes"], box_colors):

            box.set_facecolor(color)
            box.set_edgecolor(TEXT_COLOR)

        for median in boxplot["medians"]:

            median.set_color(TEXT_COLOR)

        axes[1, 0].set_xticks(
            range(1, len(box_labels) + 1)
        )

        axes[1, 0].set_xticklabels(box_labels)

        axes[1, 0].set_title(
            "Распределение ИМТ с учётом пола",
            color=TEXT_COLOR,
            fontweight="bold"
        )

        axes[1, 0].set_ylabel(
            "Индекс массы тела",
            color=TEXT_COLOR
        )

        for sex, color, label in [
            ("Мужской", "#6F9FB0", "Мужчины"),
            ("Женский", "#5B9E91", "Женщины")
        ]:

            group = [
                patient
                for patient in self.patients
                if patient["sex"] == sex
            ]

            if group:

                axes[1, 1].scatter(
                    [patient["age"] for patient in group],
                    [patient["bmi"] for patient in group],
                    color=color,
                    label=label,
                    alpha=0.75,
                    edgecolors=WHITE_COLOR
                )

        axes[1, 1].set_title(
            "Зависимость ИМТ от возраста",
            color=TEXT_COLOR,
            fontweight="bold"
        )

        axes[1, 1].set_xlabel(
            "Возраст, лет",
            color=TEXT_COLOR
        )

        axes[1, 1].set_ylabel(
            "Индекс массы тела",
            color=TEXT_COLOR
        )

        axes[1, 1].legend()

        figure.tight_layout(rect=[0, 0, 1, 0.95])

        canvas = FigureCanvasTkAgg(
            figure,
            master=window
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        window.canvas = canvas
        window.figure = figure


if __name__ == "__main__":

    root = tk.Tk()

    app = PatientRecords(root)

    root.mainloop()