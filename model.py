def calculate_category_score(answers):
    if not answers:
        return 0.0
    return sum(answers) / len(answers)


def calculate_total_score(categories, scores):
    total = 0.0
    for category, data in categories.items():
        weight = data["weight"]
        score = scores.get(category, 0.0)
        total += weight * score
    return round(total, 4)


def get_certification_status(score):
    if score >= 0.80:
        return "СЕРТИФІКОВАНО", "green"
    elif score >= 0.50:
        return "ПОТРЕБУЄ ДООПРАЦЮВАННЯ", "yellow"
    else:
        return "НЕ СЕРТИФІКОВАНО", "red"


def get_recommendations(category, score):
    recommendations = {
        "Фізична безпека": [
            "Встановіть електронний замок або систему пропусків",
            "Переставте монітор або встановіть екранну заглушку",
            "Налаштуйте автоблокування екрану через 5 хвилин",
            "Запровадьте зону обмеженого доступу для розробників",
        ],
        "Технічна безпека": [
            "Увімкніть шифрування диску негайно",
            "Встановіть та налаштуйте антивірус",
            "Підключіть корпоративний VPN",
            "Увімкніть 2FA на всіх сервісах (GitHub, пошта, хмара)",
            "Налаштуйте автоматичні оновлення ОС",
            "Налаштуйте щоденний автоматичний бекап",
        ],
        "Організаційні заходи": [
            "Розробіть та затвердіть політику ІБ",
            "Підпишіть NDA з усіма членами команди",
            "Проведіть обов'язковий інструктаж з ІБ",
            "Налаштуйте ролі та права доступу в системах",
            "Впровадьте систему логування подій",
        ],
        "Програмна безпека": [
            "Переведіть усі репозиторії в приватний режим",
            "Запровадьте обов'язковий code review",
            "Підключіть Snyk або Dependabot до репозиторію",
            "Перенесіть усі секрети в .env або vault-сховище",
            "Впровадьте корпоративний менеджер паролів",
        ]
    }

    result = []
    answers_needed = recommendations.get(category, [])
    if score < 1.0:
        # Розрахунок кількості порад залежно від "пробілів" у знаннях
        count = max(1, round((1.0 - score) * len(answers_needed)))
        result = answers_needed[:count]
    return result