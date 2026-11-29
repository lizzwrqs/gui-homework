# GUI Homework

Учебный проект по созданию графических интерфейсов на Python с использованием библиотеки Tkinter.

В репозитории представлены к огромному моему сожалению простите пожалуйста два приложения:

1. **Calculator** — графический калькулятор.
2. **Patient Records** — приложение для учёта информации о пациентах и визуализации статистики.

## Структура проекта

```text
gui-homework/
│
├── calculator/
│   └── main.py
│
├── patient_records/
│   ├── main.py
│   └── patients.json
│
├── mini_fastqc/
│
├── requirements.txt
├── .gitignore
└── README.md
```

Файл `patients.json` создаётся автоматически при первом запуске приложения для учёта пациентов.

## Используемые технологии

- Python
- Tkinter — создание графического интерфейса
- Matplotlib — построение графиков
- Faker — генерация тестовых данных
- JSON — хранение информации о пациентах

## Установка и запуск

### Windows

**1. Установите Python**

Скачайте и установите Python с официального сайта: https://www.python.org/downloads/

Во время установки отметьте пункт **Add Python to PATH**.

Также потребуется Git: https://git-scm.com/downloads

**2. Скачайте проект**

Откройте PowerShell и выполните команды:

```powershell
git clone https://github.com/lizzwrqs/gui-homework.git
cd gui-homework
```

**3. Создайте виртуальное окружение**

```powershell
py -m venv .venv
```

Активируйте его:

```powershell
.\.venv\Scripts\Activate.ps1
```

**4. Установите зависимости**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux (Ubuntu)

**1. Установите необходимые компоненты**

Откройте терминал и выполните:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-tk git
```

**2. Скачайте проект**

```bash
git clone https://github.com/lizzwrqs/gui-homework.git
cd gui-homework
```

**3. Создайте и активируйте виртуальное окружение**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**4. Установите зависимости**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Запуск приложений

Все команды необходимо выполнять из корневой папки проекта при активированном виртуальном окружении.

### 1. Calculator

```bash
python calculator/main.py
```

Калькулятор поддерживает:
- сложение, вычитание, умножение и деление;
- вычисление квадратного корня;
- ввод выражений с клавиатуры и с помощью кнопок интерфейса;
- обработку некорректного ввода и исключительных ситуаций.

### 2. Patient Records

```bash
python patient_records/main.py
```

Приложение позволяет:
- просматривать список пациентов в виде таблицы;
- добавлять, редактировать и удалять записи;
- рассчитывать индекс массы тела (ИМТ);
- просматривать сводную статистику в виде четырёх графиков;
- сохранять данные в формате JSON.

При первом запуске автоматически создаётся файл с 100 тестовыми записями пациентов. При последующих запусках данные загружаются из `patients.json`.

## Дополнительная информация

Для завершения работы виртуального окружения используйте команду:

```bash
deactivate
```
