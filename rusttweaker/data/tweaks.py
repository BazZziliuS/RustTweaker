"""Определения твиков — команды точно из декомпилированного оригинала."""

TWEAK_CATEGORIES = {
    "recommends_group": "Рекомендуемые",
    "visual_effects_group": "Визуальные эффекты",
    "interface_group": "Интерфейс",
    "experemental_group": "Экспериментальные",
}

TWEAKS = {
    # ══════ Рекомендуемые ══════
    "trash_settings": {
        "name": "Отключить паразитные параметры",
        "description": "Отключает ненужные визуальные эффекты для повышения FPS",
        "category": "recommends_group",
        "images": {"on": "19.webp", "off": "18.webp"},
        "commands": {
            "client.headbob": "False",
            "client.hurtpunch": "False",
            "global.showblood": "False",
            "global.censorrecordings": "False",
            "shoutcaststreamer.allowinternetstreams": "False",
            "effects.hurtoverlay": "False",
            "effects.hurtoverleyapplylighting": "False",
            "effects.bloom": "False",
            "effects.shafts": "False",
            "effects.lensdirt": "False",
            "graphics.branding": "False",
            "gametip.showgametips": "False",
            "graphicssettings.particleraycastbudget": "False",
            "graphicssettings.pixellightcount": "False",
            "ui.showbeltbarbinds": "False",
            "water.quality": "False",
            "effects.vignet": "False",
            "global.processmidiinput": "False",
            "player.cold_breath": "False",
            "client.hascompletedtutorial": "True",
            "render.instanced_rendering": "True",
            "graphicssettings.billboardsfacecameraposition": "True",
        },
    },
    "legs_vision": {
        "name": "Отключить отображение ног",
        "description": "Скрывает модель ног персонажа от первого лица",
        "category": "recommends_group",
        "images": {"on": "Отключить_отображение_ног_ВКЛ.webp", "off": "Отключить_отображение_ног_ВЫКЛ.webp"},
        "commands": {
            "legs.enablelegs": "False",
        },
    },
    "shake_cam": {
        "name": "Уменьшить тряску камеры",
        "description": "Снижает тряску камеры при беге, стрельбе и получении урона",
        "category": "recommends_group",
        "images": {"on": "15.webp", "off": "14.webp"},
        "commands": {
            "client.clampscreenshake": "True",
            "client.allowcameratiltondpv": "False",
        },
    },
    "cross_on_the_threes": {
        "name": "Улучшить видимость крестиков на деревьях",
        "description": "Делает крестики на деревьях более заметными",
        "category": "recommends_group",
        "images": {"on": "Улучшить_видимость_крестиков_на_деревьях_ВКЛ.webp", "off": "Улучшить_видимость_крестиков_на_деревьях_ВЫКЛ.webp"},
        "commands": {
            "accessibility.treemarkercolor": "True",
        },
    },
    "disable_secure_occlusion": {
        "name": "Отключить occlusion culling",
        "description": "Отключает систему скрытия невидимых объектов (может повысить FPS)",
        "category": "recommends_group",
        "images": {"on": "Фоновое_изображение_1.webp", "off": "Фоновое_изображение_1.webp"},
        "commands": {
            "culling.safemode": "True",
        },
    },
    "admin_tp": {
        "name": "Админский телепорт",
        "description": "Включает телепорт по маркеру на карте (требуются права администратора)",
        "category": "recommends_group",
        "images": {"on": "26.webp", "off": "25.webp"},
        "commands": {
            "global.enable_marker_teleport": "True",
        },
    },

    # ══════ Визуальные эффекты ══════
    "disable_the_wreckage": {
        "name": "Полностью отключить обломки",
        "description": "Убирает обломки разрушенных построек, звуки разрушения остаются",
        "category": "visual_effects_group",
        "images": {"on": "20.webp", "off": "21.webp"},
        "commands": {
            "effects.maxgibdist": "150",
            "effects.maxgibs": "False",
            "effects.maxgiblife": "False",
            "effects.mingiblife": "False",
        },
    },
    "disable_eyes_animation": {
        "name": "Отключить анимацию глаз игроков",
        "description": "Отключает анимацию моргания и движения глаз",
        "category": "visual_effects_group",
        "images": {"on": "16.webp", "off": "17.webp"},
        "commands": {
            "player.eye_blinking": "False",
            "player.eye_movement": "False",
        },
    },
    "disable_leg_deformity": {
        "name": "Отключить деформацию ног",
        "description": "Возвращает старую анимацию без деформации модели ног",
        "category": "visual_effects_group",
        "images": {"on": "1.webp", "off": "2.webp"},
        "commands": {
            "player.footik": "False",
        },
    },
    "disable_stroboscope": {
        "name": "Отключить стробоскопы",
        "description": "Убирает мигающие световые эффекты, значительно повышает FPS",
        "category": "visual_effects_group",
        "images": {"on": "4.webp", "off": "3.webp"},
        "commands": {
            "strobelight.forceoff": "True",
        },
    },
    "fast_head_rotate": {
        "name": "Ускорить поворот головы через ALT",
        "description": "Увеличивает скорость возврата камеры при использовании ALT",
        "category": "visual_effects_group",
        "images": {"on": "5.webp", "off": "6.webp"},
        "commands": {
            "client.headlerp": "10",
            "headlerp_inertia": "True",
        },
    },
    "small_item_in_hand": {
        "name": "Уменьшить предметы в руке",
        "description": "Уменьшает размер модели предмета в руках персонажа",
        "category": "visual_effects_group",
        "images": {"on": "22.webp", "off": "24.webp"},
        "commands": {
            "graphics.vm_fov_scale": "True",
        },
    },

    # ══════ Интерфейс ══════
    "return_events_textannounce": {
        "name": "Вернуть текстовые уведомления об ивентах",
        "description": "Возвращает текстовые уведомления о событиях на сервере",
        "category": "interface_group",
        "images": {"on": "Вернуть_текстовые_уведомления_об_ивентах_ВКЛ.webp", "off": "Вернуть_текстовые_уведомления_об_ивентах_ВЫКЛ.webp"},
        "commands": {
            "ui.monumentnotificationtoasts": "False",
        },
    },
    "disable_craft_delay": {
        "name": "Убрать задержку в меню автокрафта",
        "description": "Удаляет задержку при использовании автокрафта",
        "category": "interface_group",
        "images": {"on": "Убрать_задержку_в_меню_автокрафта.webp", "off": "Убрать_задержку_в_меню_автокрафта.webp"},
        "commands": {
            "inventory.quickcraftdelay": "False",
        },
    },
    "smalltime_bag_unclaim": {
        "name": "Снизить задержку при удалении спальников",
        "description": "Уменьшает время ожидания при снятии привязки спального мешка",
        "category": "interface_group",
        "images": {"on": "7.webp", "off": "8.webp"},
        "commands": {
            "client.bag_unclaim_duration": "0.1",
        },
    },
    "add_map_info": {
        "name": "Добавить информацию о карте в меню F8",
        "description": "Показывает дополнительную информацию о карте в консоли",
        "category": "interface_group",
        "images": {"on": "Добавить_информацию_о_карте_в_меню_F8_ВКЛ.webp", "off": "Добавить_информацию_о_карте_в_меню_F8_ВЫКЛ.webp"},
        "commands": {
            "debug.showworldinfoinperformancereadout": "True",
        },
    },
    "disable_show_errors": {
        "name": "Отключить отображение клиентских ошибок",
        "description": "Скрывает всплывающие сообщения об ошибках клиента",
        "category": "interface_group",
        "images": {"on": "Отключить_отображение_клиентских_ошибок_ВКЛ.webp", "off": "Отключить_отображение_клиентских_ошибок_ВЫКЛ.webp"},
        "commands": {
            "console.erroroverlay": "False",
        },
    },
    "add_admin_gestures": {
        "name": "Добавить админские жесты",
        "description": "Добавляет дополнительные жесты в радиальное меню (для админов)",
        "category": "interface_group",
        "images": {"on": "Добавить_админские_жесты_ВКЛ.webp", "off": "Добавить_админские_жесты_ВЫКЛ.webp"},
        "commands": {
            "gesturecollection.showadmincinematicgesturesinbindings": "True",
        },
    },
    "convenient_skin_sorting": {
        "name": "Удобная сортировка скинов",
        "description": "Улучшает интерфейс выбора скинов",
        "category": "interface_group",
        "images": {"on": "29.webp", "off": "30.webp"},
        "commands": {
            "client.sortskinsrecentlyused": "True",
        },
    },
    "enlarged_console": {
        "name": "Увеличенная консоль",
        "description": "Увеличивает размер окна консоли F1",
        "category": "interface_group",
        "images": {"on": "28.webp", "off": "27.webp"},
        "commands": {
            "global.consolescale": "16",
        },
    },

    # ══════ Экспериментальные ══════
    "server_hitmarks": {
        "name": "Серверный хитмаркер",
        "description": "Включает серверную проверку попаданий для более точного хитмаркера",
        "category": "experemental_group",
        "images": {"on": "Серверный_хитмаркер.webp", "off": "Серверный_хитмаркер.webp"},
        "commands": {
            "hitnotify.notification_level": "True",
        },
    },
    "old_announce_for_take_item": {
        "name": "Старые уведомления о подборе предметов",
        "description": "Возвращает старый стиль уведомлений при подборе предметов",
        "category": "experemental_group",
        "images": {"on": "10.webp", "off": "9.webp"},
        "commands": {
            "global.showitempickupnotices": "True",
            "global.showitemcountsonpickup": "True",
            "global.usesingleitempickupnotice": "False",
        },
    },
    "small_time_use_menu": {
        "name": "Снизить задержку вызова радиального меню",
        "description": "Уменьшает время появления радиального меню",
        "category": "experemental_group",
        "images": {"on": "Снизить_задержку_вызова_радиального_меню.webp", "off": "Снизить_задержку_вызова_радиального_меню.webp"},
        "commands": {
            "input.holdtime": "0.15",
        },
    },
    "left_handed": {
        "name": "Режим левши",
        "description": "Переносит модель оружия в левую руку",
        "category": "experemental_group",
        "images": {"on": "23.webp", "off": "24.webp"},
        "commands": {
            "graphics.vm_horizontal_flip": "True",
        },
    },
}
