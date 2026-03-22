"""Определения настроек графики и пресеты — точно как в оригинале.

Оригинал использует числовые значения (0, 1, 2, 3) как уровни слайдера.
"""

GRAPHICS_SETTINGS = {
    "shadows": {
        "name": "Качество теней",
        "command": "graphics.shadowquality",
        "options": ["Производительность", "Жёсткие тени", "Мягкие тени"],
        "images": {0: "11.webp", 1: "12.webp", 2: "13.webp"},
    },
    "textures": {
        "name": "Качество текстур",
        "command": "graphics.texturequality",
        "options": ["Картошка", "Низкое", "Среднее", "Высокое"],
        "images": {
            0: "Качество_текстур_КАРТОШКА.webp",
            1: "Качество_текстур_НИЗКОЕ.webp",
            2: "Качество_текстур_СРЕДНЕЕ.webp",
            3: "Качество_текстур_ВЫСОКОЕ.webp",
        },
    },
    "lighting": {
        "name": "Качество освещения",
        "command": "graphics.quality",
        "options": ["Низкое", "Среднее", "Высокое"],
        "images": {
            0: "Качество_освещения_НИЗКОЕ.webp",
            1: "Качество_освещения_СРЕДНЕЕ.webp",
            2: "Качество_освещения_ВЫСОКОЕ.webp",
        },
    },
    "trees": {
        "name": "Качество деревьев",
        "command": "tree.quality",
        "options": ["Низкое", "Среднее", "Высокое", "Запредельное"],
        "images": {
            0: "Качество_деревьев_НИЗКОЕ.webp",
            1: "Качество_деревьев_СРЕДНЕЕ.webp",
            2: "Качество_деревьев_ВЫСОКОЕ.webp",
            3: "Качество_деревьев_ЗАПРЕДЕЛЬНОЕ.webp",
        },
    },
    "reflections_on_the_water": {
        "name": "Отражения на воде",
        "command": "water.quality",
        "options": ["Отключены", "Средние", "Высокие"],
        "images": {
            0: "Отражения_на_воде_ОТКЛЮЧЕНЫ.webp",
            1: "Отражения_на_воде_СРЕДНИЕ.webp",
            2: "Отражения_на_воде_ВЫСОКИЕ.webp",
        },
    },
    "grass": {
        "name": "Качество травы",
        "command": "grass.quality",
        "options": ["Комбат", "Среднее", "Высокое"],
        "images": {
            0: "Качество_травы_КОМБАТ.webp",
            1: "Качество_травы_СРЕДНЕЕ.webp",
            2: "Качество_травы_ВЫСОКОЕ.webp",
        },
    },
    "clouds": {
        "name": "Качество облаков",
        "command": "cloud.quality",
        "options": ["Минимальное", "Оптимальное", "Высокое"],
        "images": {
            0: "Качество_облаков_МИНИМАЛЬНОЕ.webp",
            1: "Качество_облаков_ОПТИМАЛЬНОЕ.webp",
            2: "Качество_облаков_ВЫСОКОЕ.webp",
        },
    },
    "smoothing": {
        "name": "Сглаживание",
        "command": "graphics.antialiasing",
        "options": ["Отключено", "Слабое", "Оптимальное", "Сильное"],
        "images": {
            0: "Сглаживание_ОТКЛЮЧЕНО.webp",
            1: "Сглаживание_СЛАБОЕ.webp",
            2: "Сглаживание_ОПТИМАЛЬНОЕ.webp",
            3: "Сглаживание_СИЛЬНОЕ.webp",
        },
    },
    "glass_reflection": {
        "name": "Отражения стекла",
        "command": "graphics.reflections",
        # В оригинале: 0 = ВКЛ, 2 = ВЫКЛ (инвертировано)
        "options": ["Вкл", "Выкл"],
        "values": [0, 2],  # маппинг индекс → значение для cfg
        "images": {
            0: "Отражения_ВКЛ.webp",
            2: "Отражениы_ВЫКЛ.webp",
        },
    },
}

# 4 пресета как в оригинале (значения — индексы слайдера)
GRAPHICS_PRESETS = {
    "efficiency": {
        "label": "Производительность",
        "settings": {
            "shadows": 0, "textures": 0, "lighting": 0, "trees": 0,
            "reflections_on_the_water": 0, "grass": 0, "clouds": 0,
            "smoothing": 0, "glass_reflection": 2,
        },
    },
    "combat": {
        "label": "Комбат",
        "settings": {
            "shadows": 0, "textures": 1, "lighting": 0, "trees": 2,
            "reflections_on_the_water": 0, "grass": 0, "clouds": 0,
            "smoothing": 0, "glass_reflection": 2,
        },
    },
    "balance": {
        "label": "Баланс",
        "settings": {
            "shadows": 2, "textures": 2, "lighting": 1, "trees": 2,
            "reflections_on_the_water": 2, "grass": 2, "clouds": 1,
            "smoothing": 2, "glass_reflection": 2,
        },
    },
    "graphic": {
        "label": "Графика",
        "settings": {
            "shadows": 2, "textures": 3, "lighting": 2, "trees": 3,
            "reflections_on_the_water": 2, "grass": 2, "clouds": 2,
            "smoothing": 3, "glass_reflection": 0,
        },
    },
}
