def print_separator(char="─", width=60):
    print(char * width)


def print_report(categories, scores, total_score, status):
    print_separator("═")
    print("           ЗВІТ СЕРТИФІКАЦІЇ РОБОЧОГО МІСЦЯ З ІБ")
    print_separator("═")

    for category, data in categories.items():
        score = scores.get(category, 0.0)
        percent = round(score * 100, 1)

        # Створення прогрес-бару
        bar_filled = int(score * 20)
        bar = "█" * bar_filled + "░" * (20 - bar_filled)

        print(f"\n {category} (вага: {int(data['weight'] * 100)}%)")
        print(f" [{bar}] {percent}%")
        print_separator()

    print(f"\n ЗАГАЛЬНИЙ ІНДЕКС ЗАХИЩЕНОСТІ: {round(total_score * 100, 1)}%")
    print(f" СТАТУС: {status}")
    print_separator("=")