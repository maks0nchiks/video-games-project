"""
from load_data import load_data


def count_records(data):
    return len(data)

def calculate_global_sales(data):
    total = 0

    for row in data:
        total += float(row["Global_Sales"])

    return total

def top_games(data, n=10):
    sorted_data = sorted(
        data,
        key=lambda row: float(row["Global_Sales"]),
        reverse=True
    )

    return sorted_data[:n]

def sales_by_genre(data):
    genre_sales = {}

    for row in data:
        genre = row["Genre"]
        sales = float(row["Global_Sales"])
        genre_sales[genre] = genre_sales.get(genre, 0) + sales

    sorted_genre_sales = dict(sorted(
    genre_sales.items(),
    key=lambda item: item[1],
    reverse=True
    ))

    return sorted_genre_sales

def best_genre(data):
    genre_sales = sales_by_genre(data)

    for genre, sales in genre_sales.items():
        break

    return genre, sales

def sales_by_year(data):
    year_sales = {}

    for row in data:
        year = row["Year"]

        if year == "N/A" or not year:
            continue

        sales = float(row["Global_Sales"])
        year_sales[year] = year_sales.get(year, 0) + sales

    return dict(sorted(
        year_sales.items(),
        key=lambda item: int(item[0])
    ))

def compare_genres(data, genre1, genre2):
    stats = {
        genre1: {"sales": 0, "count": 0},
        genre2: {"sales": 0, "count": 0}
    }

    for row in data:
        genre = row["Genre"]

        if genre in stats:
            stats[genre]["sales"] += float(row["Global_Sales"])
            stats[genre]["count"] += 1

    result = {}

    for genre, values in stats.items():
        result[genre] = values["sales"] / values["count"]

    return result

def average_sales_by_year(data):
    year_stats = {}

    for row in data:
        year = row["Year"]

        if year == "N/A" or not year:
            continue

        sales = float(row["Global_Sales"])

        if year not in year_stats:
            year_stats[year] = {"sales": 0, "count": 0}

        year_stats[year]["sales"] += sales
        year_stats[year]["count"] += 1

    averages = {}

    for year, values in year_stats.items():
        averages[year] = values["sales"] / values["count"]

    return dict(sorted(averages.items(), key=lambda item: int(item[0])))

def average_japan_share(data):
    total = 0
    count = 0

    for row in data:
        global_sales = float(row["Global_Sales"])

        if global_sales <= 0:
            continue

        share = float(row["JP_Sales"]) / global_sales * 100

        total += share
        count += 1

    return total / count



from pathlib import Path


def save_results(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Количество записей: {count_records(data)}\n")
        file.write(
            f"Суммарные мировые продажи: "
            f"{calculate_global_sales(data):.2f} млн\n"
        )

        genre, sales = best_genre(data)
        file.write(f"Самый продаваемый жанр: {genre} ({sales:.2f} млн)\n")

        file.write("\nПродажи по годам:\n")
        for year, sales in sales_by_year(data).items():
            file.write(f"{year}: {sales:.2f} млн\n")

        file.write("\nСредние продажи одной игры:\n")
        comparison = compare_genres(data, "Action", "Sports")
        for genre, value in comparison.items():
            file.write(f"{genre}: {value:.3f} млн\n")

        file.write(
            f"\nСредняя доля японских продаж: "
            f"{average_japan_share(data):.2f}%\n"
        )



# вывод

if __name__ == "__main__":
    data = load_data()
    print("-"*25)

    print("Количество записей:", count_records(data))
    print(f"Суммарные мировые продажи: {calculate_global_sales(data):.2f}")
    print("\n")

    print("Топ-10 игр:")
    for game in top_games(data):
        print(f'{game["Name"]}: {game["Global_Sales"]}')
    print("\n")

    print("Топ-10 жанров:")
    for genre, sales in list(sales_by_genre(data).items())[:10]:
        print(f"{genre}: {sales:.2f}")
    print("\n")

    genre, sales = best_genre(data)
    print(f"Самый продаваемый жанр: {genre} ({sales:.2f})")
    print("\n")

    print("Продажи по годам:")
    for year, sales in sales_by_year(data).items():
        print("%s: %6.2f" %(year, sales))
    print("\n")

    comparison = compare_genres(data, "Action", "Sports")
    print("\nСредние продажи одной игры:")
    for genre, value in comparison.items():
        print(f"{genre}: {value:.3f}")
    print("\n")

    print("Средние продажи одной игры по годам:")
    for year, average in average_sales_by_year(data).items():
        print(f"{year}: {average:.3f}")
    print("\n")

    print(f"\nСредняя доля японских продаж: {average_japan_share(data):.2f}%")

    results_path = (
        Path(__file__).resolve().parent.parent
        / "results"
        / "answers.txt"
    )

    results_path.parent.mkdir(parents=True, exist_ok=True)
    save_results(data, results_path)

    print(f"\nРезультаты сохранены в {results_path}")
"""


from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from load_data import load_data


def count_records(data):
    return len(data)


def calculate_global_sales(data):
    total = 0

    for row in data:
        total += float(row["Global_Sales"])

    return total


def top_games(data, n=10):
    sorted_data = sorted(
        data,
        key=lambda row: float(row["Global_Sales"]),
        reverse=True
    )

    return sorted_data[:n]


def sales_by_genre(data):
    genre_sales = {}

    for row in data:
        genre = row["Genre"]
        sales = float(row["Global_Sales"])
        genre_sales[genre] = genre_sales.get(genre, 0) + sales

    return dict(sorted(
        genre_sales.items(),
        key=lambda item: item[1],
        reverse=True
    ))


def sales_by_platform(data):
    platform_sales = {}

    for row in data:
        platform = row["Platform"]
        sales = float(row["Global_Sales"])
        platform_sales[platform] = platform_sales.get(platform, 0) + sales

    return dict(sorted(
        platform_sales.items(),
        key=lambda item: item[1],
        reverse=True
    ))


def best_genre(data):
    return next(iter(sales_by_genre(data).items()))


def best_platform(data):
    return next(iter(sales_by_platform(data).items()))


def sales_by_year(data):
    year_sales = {}

    for row in data:
        year = row["Year"]

        if year == "N/A" or not year:
            continue

        sales = float(row["Global_Sales"])
        year_sales[year] = year_sales.get(year, 0) + sales

    return dict(sorted(
        year_sales.items(),
        key=lambda item: int(item[0])
    ))


def compare_genres(data, genre1, genre2):
    stats = {
        genre1: {"sales": 0, "count": 0},
        genre2: {"sales": 0, "count": 0}
    }

    for row in data:
        genre = row["Genre"]

        if genre in stats:
            stats[genre]["sales"] += float(row["Global_Sales"])
            stats[genre]["count"] += 1

    result = {}

    for genre, values in stats.items():
        result[genre] = values["sales"] / values["count"]

    return result


def average_sales_by_year(data):
    year_stats = {}

    for row in data:
        year = row["Year"]

        if year == "N/A" or not year:
            continue

        sales = float(row["Global_Sales"])

        if year not in year_stats:
            year_stats[year] = {"sales": 0, "count": 0}

        year_stats[year]["sales"] += sales
        year_stats[year]["count"] += 1

    averages = {}

    for year, values in year_stats.items():
        averages[year] = values["sales"] / values["count"]

    return dict(sorted(
        averages.items(),
        key=lambda item: int(item[0])
    ))


def average_japan_share(data):
    total = 0
    count = 0

    for row in data:
        global_sales = float(row["Global_Sales"])

        if global_sales <= 0:
            continue

        share = float(row["JP_Sales"]) / global_sales * 100

        total += share
        count += 1

    return total / count


def numpy_analysis(data):
    values = np.array([
        float(row["Global_Sales"])
        for row in data
    ])

    above_average = values[values > values.mean()]

    table = np.array([
        [
            float(row["NA_Sales"]),
            float(row["EU_Sales"])
        ]
        for row in data
    ])

    result = []

    result.append("NUMPY")
    result.append(f"Форма массива продаж: {values.shape}")
    result.append(f"Средние продажи: {values.mean():.3f}")
    result.append(f"Максимальные продажи: {values.max():.2f}")
    result.append(
        f"Количество значений выше среднего: {len(above_average)}"
    )
    result.append(f"Форма таблицы продаж: {table.shape}")
    result.append("Первые три строки таблицы NA/EU:")
    result.append(str(table[:3, :2]))

    return "\n".join(result)


def create_charts(data, charts_dir):
    charts_dir.mkdir(parents=True, exist_ok=True)

    # 1. Линейный график продаж по годам
    yearly_sales = sales_by_year(data)

    fig, ax = plt.subplots()
    ax.plot(
        list(yearly_sales.keys()),
        list(yearly_sales.values()),
        marker="o"
    )
    ax.set_title("Мировые продажи видеоигр по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Продажи, млн копий")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True)
    fig.savefig(
        charts_dir / "sales_by_year.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)

    # 2. Столбчатый график продаж по жанрам
    genre_sales = sales_by_genre(data)

    fig, ax = plt.subplots()
    ax.bar(
        list(genre_sales.keys()),
        list(genre_sales.values())
    )
    ax.set_title("Мировые продажи по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Продажи, млн копий")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", rotation=45)
    fig.savefig(
        charts_dir / "sales_by_genre.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)

    # 3. Гистограмма мировых продаж
    values = [
        float(row["Global_Sales"])
        for row in data
    ]

    fig, ax = plt.subplots()
    ax.hist(values, bins=30)
    ax.set_title("Распределение мировых продаж игр")
    ax.set_xlabel("Продажи, млн копий")
    ax.set_ylabel("Количество игр")
    fig.savefig(
        charts_dir / "sales_distribution.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)

    # 4. Диаграмма рассеяния продаж в Северной Америке и Европе
    na_sales = [
        float(row["NA_Sales"])
        for row in data
    ]

    eu_sales = [
        float(row["EU_Sales"])
        for row in data
    ]

    fig, ax = plt.subplots()
    ax.scatter(na_sales, eu_sales, alpha=0.4)
    ax.set_title("Продажи в Северной Америке и Европе")
    ax.set_xlabel("Северная Америка, млн копий")
    ax.set_ylabel("Европа, млн копий")
    fig.savefig(
        charts_dir / "sales_scatter.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)


def save_results(data, filename, numpy_result):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Количество записей: {count_records(data)}\n")

        file.write(
            f"Суммарные мировые продажи: "
            f"{calculate_global_sales(data):.2f} млн\n"
        )

        genre, sales = best_genre(data)
        file.write(
            f"Самый продаваемый жанр: {genre} ({sales:.2f} млн)\n"
        )

        platform, sales = best_platform(data)
        file.write(
            f"Самая продаваемая платформа: "
            f"{platform} ({sales:.2f} млн)\n"
        )

        file.write("\nПродажи по годам:\n")
        for year, sales in sales_by_year(data).items():
            file.write(f"{year}: {sales:.2f} млн\n")

        file.write("\nСредние продажи одной игры:\n")
        comparison = compare_genres(data, "Action", "Sports")

        for genre, value in comparison.items():
            file.write(f"{genre}: {value:.3f} млн\n")

        file.write(
            f"\nСредняя доля японских продаж: "
            f"{average_japan_share(data):.2f}%\n"
        )

        file.write("\n" + numpy_result + "\n")


if __name__ == "__main__":
    data = load_data()

    project_dir = Path(__file__).resolve().parent.parent
    results_dir = project_dir / "results"
    charts_dir = project_dir / "charts"

    results_dir.mkdir(parents=True, exist_ok=True)

    numpy_result = numpy_analysis(data)

    save_results(
        data,
        results_dir / "answers.txt",
        numpy_result
    )

    create_charts(data, charts_dir)

    print("Количество записей:", count_records(data))
    print("Суммарные мировые продажи:", f'{calculate_global_sales(data):.2f}')

    print("\nТоп-10 игр:")
    for game in top_games(data):
        print(f'{game["Name"]}: {game["Global_Sales"]}')

    print("\nТоп-10 жанров:")
    for genre, sales in list(sales_by_genre(data).items())[:10]:
        print(f"{genre}: {sales:.2f}")

    print("\nТоп-10 платформ:")
    for platform, sales in list(sales_by_platform(data).items())[:10]:
        print(f"{platform}: {sales:.2f}")

    print("\nСредние продажи Action и Sports:")
    for genre, value in compare_genres(data, "Action", "Sports").items():
        print(f"{genre}: {value:.3f}")

    print("\n" + numpy_result)

    print("\nРезультаты сохранены:", results_dir / "answers.txt")
    print("Графики сохранены:", charts_dir)