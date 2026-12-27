# === Stage 22: Аномальные значения ===
# Project: SwimSplits
import statistics

def detect_outliers(swim_set, field="time"):
    values = [swim_set[i][field] for i in range(len(swim_set)) if swim_set[i].get(field) is not None]
    if len(values) < 3:
        return []
    mean = statistics.mean(values)
    std_dev = statistics.pstdev(values)
    if std_dev == 0:
        return []
    lower_bound = mean - 2 * std_dev
    upper_bound = mean + 2 * std_dev
    outliers = []
    for i in range(len(swim_set)):
        value = swim_set[i].get(field)
        if value is not None and (value < lower_bound or value > upper_bound):
            outliers.append(swim_set[i])
    return outliers

def print_outliers(swim_set, field="time"):
    outliers = detect_outliers(swim_set, field)
    if not outliers:
        print("Аномальных значений не найдено.")
        return
    print(f"Найдено {len(outliers)} аномальное(ых) значений по полю '{field}':")
    for swim in outliers:
        print(f"  Дата: {swim.get('date')}, Стиль: {swim.get('style')}, "
              f"Дистанция: {swim.get('distance')}, {field}={swim.get(field)}")
