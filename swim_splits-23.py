# === Stage 23: Серии по дням ===
# Project: SwimSplits
from datetime import date, timedelta
from collections import Counter


def find_series(swim_dates):
    """Находит максимальную серию подряд идущих дней из дат заплывов.

    swim_dates: итерируемый объект с объектами date.
    Возвращает список date, образующий самую длинную серию.
    Если серий несколько с одинаковой длиной, возвращается самая ранняя.
    """
    if not swim_dates:
        return []

    dates = sorted(set(swim_dates))
    longest = [dates[0]]
    current = [dates[0]]

    for i in range(1, len(dates)):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            current.append(dates[i])
        else:
            if len(current) > len(longest):
                longest = current
            current = [dates[i]]

    if len(current) > len(longest):
        longest = current

    return longest


def count_series_lengths(swim_dates):
    """Считает длину каждой серии подряд идущих дней.

    Возвращает список int с длинами серий.
    """
    if not swim_dates:
        return []

    dates = sorted(set(swim_dates))
    lengths = []
    current = 1

    for i in range(1, len(dates)):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            current += 1
        else:
            lengths.append(current)
            current = 1
    lengths.append(current)

    return lengths


def group_by_day(swims):
    """Группирует заплывы по дате.

    swims: итерируемый объект с объектами, имеющими атрибут date.
    Возвращает dict вида {date: [swim, ...]}.
    """
    grouped = {}
    for swim in swims:
        grouped.setdefault(swim.date, []).append(swim)

    return grouped


def get_streak_info(swim_dates):
    """Формирует сводку о сериях заплывов.

    Возвращает словарь со следующей информацией:
    - longest: длина самой длинной серии
    - longest_dates: список дат самой длинной серии
    - total_series: общее число серий
    - best_streak: длина самой длинной серии (alias для longest)
    """
    if not swim_dates:
        return {
            "longest": 0,
            "longest_dates": [],
            "total_series": 0,
            "best_streak": 0,
        }

    longest = find_series(swim_dates)
    lengths = count_series_lengths(swim_dates)

    return {
        "longest": len(longest),
        "longest_dates": longest,
        "total_series": len(lengths),
        "best_streak": len(longest),
    }


def most_active_day(swims):
    """Находит дату с наибольшим числом заплывов.

    При равенстве выбирается самая ранняя дата.
    Возвращает date с максимальным числом заплывов.
    """
    if not swims:
        return None

    counter = Counter(swim.date for swim in swims)
    return counter.most_common(1)[0][0]


def is_active_streak(swim_dates, today):
    """Проверяет, продолжается ли текущая серия заплывов.

    swim_dates: итерируемый объект с объектами date.
    today: текущая дата, к которой относится проверка.
    Возвращает True, если заплыв был вчера или сегодня.
    """
    dates = set(swim_dates)
    return today in dates or (today - timedelta(days=1)) in dates


def split_dates_by_style(swim_dates, styles):
    """Группирует даты заплывов по стилям.

    styles: итерируемый объект со строками (напр. 'кроль', 'брас').
    swim_dates: итерируемый объект с объектами date.
    Возвращает dict вида {style: [date, ...]}.
    """
    result = {style: [] for style in styles}
    for swim_date in swim_dates:
        if swim_date in result:
            result[swim_date].append(swim_date)

    return result


def days_gap_between_dates(a, b):
    """Возвращает разницу в днях между двумя датами.

    Возвращает неотрицательное целое число.
    """
    return abs((a - b).days)


def consecutive_day_count(swim_dates, reference_date):
    """Считает, сколько дней подряд были заплывы до reference_date.

    reference_date: дата, с которой начинается отсчёт (напр. сегодня).
    Возвращает число дней подряд идущих заплывов, включая reference_date.
    """
    dates = set(swim_dates)
    count = 0
    current = reference_date

    while current in dates:
        count += 1
        current -= timedelta(days=1)

    return count


def longest_streak_ending_on(swim_dates, reference_date):
    """Находит самую длинную серию заплывов, завершившуюся reference_date.

    Возвращает список date, образующий серию, оканчивающуюся reference_date.
    Если заплыва не было в reference_date, возвращается пустой список.
    """
    dates = set(swim_dates)
    if reference_date not in dates:
        return []

    streak = [reference_date]
    current = reference_date - timedelta(days=1)

    while current in dates:
        streak.append(current)
        current -= timedelta(days=1)

    return streak


def summary_report(swims):
    """Формирует текстовый отчёт о сводке заплывов.

    Возвращает строку с информацией о сериях.
    """
    swim_dates = [swim.date for swim in swims]
    info = get_streak_info(swim_dates)

    report = []
    report.append("Сводка по сериям заплывов")
    report.append("-" * 30)
    report.append(f"Дней подряд: {info['longest']}")
    report.append(f"Всего серий: {info['total_series']}")

    if info["longest_dates"]:
        start = info["longest_dates"][0]
        end = info["longest_dates"][-1]
        report.append(f"Лучшая серия: {start} - {end}")

    return "\n".join(report)
