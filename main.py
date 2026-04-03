from ask import CATEGORIES
from model import (
    calculate_category_score,
    calculate_total_score,
    get_certification_status,
    get_recommendations
)
from report import print_report


def ask_questions(category, questions):
    print(f"\n{'─' * 60}")
    print(f" Категорія: {category}")
    print(f"{'─' * 60}")

    answers = []
    for i, question in enumerate(questions, 1):
        while True:
            answer = input(f" {i}. {question}\n [1 - Так / 0 - Ні]: ").strip()
            if answer in ("0", "1"):
                answers.append(int(answer))
                break
            print("(!) Помилка: Введіть 1 або 0")
    return answers


def main():
    print("=" * 60)
    print("       СИСТЕМА ОЦІНКИ ЗАХИЩЕНОСТІ РОБОЧОГО МІСЦЯ")
    print("    Сертифікація АРМ з питань інформаційної безпеки")
    print("=" * 60)

    scores = {}
    all_recommendations = {}

    # Цикл опитування
    for category, data in CATEGORIES.items():
        answers = ask_questions(category, data["questions"])
        score = calculate_category_score(answers)
        scores[category] = score

        # Отримання рекомендацій, якщо результат не ідеальний
        recs = get_recommendations(category, score)
        if recs:
            all_recommendations[category] = recs

    # Розрахунок результатів
    total_score = calculate_total_score(CATEGORIES, scores)
    status, _ = get_certification_status(total_score)

    # Вивід звіту
    print_report(CATEGORIES, scores, total_score, status)

    # Вивід рекомендацій
    if all_recommendations:
        print("\n РЕКОМЕНДАЦІЇ ЩОДО ПОКРАЩЕННЯ:")
        print("─" * 60)
        for category, recs in all_recommendations.items():
            print(f"\n {category}:")
            for rec in recs:
                print(f" • {rec}")
        print("=" * 60)


if __name__ == "__main__":
    main()