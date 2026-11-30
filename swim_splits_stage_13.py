# === Stage 13: Избранное ===
# Project: SwimSplits
import datetime


class Favorite:
    def __init__(self, swim_id, is_favorite=False):
        self.swim_id = swim_id
        self.is_favorite = is_favorite


class FavoriteStore:
    def __init__(self):
        self._favorites = {}

    def add_favorite(self, swim_id):
        if swim_id in self._favorites:
            return
        self._favorites[swim_id] = Favorite(swim_id, True)

    def remove_favorite(self, swim_id):
        self._favorites.pop(swim_id, None)

    def is_favorite(self, swim_id):
        return swim_id in self._favorites

    def favorites(self):
        result = []
        for swim_id in sorted(self._favorites):
            result.append(swim_id)
        return result


def demo():
    store = FavoriteStore()
    dates = [
        datetime.date(2024, 1, 15),
        datetime.date(2024, 1, 22),
        datetime.date(2023, 12, 30),
    ]
    styles = ["freestyle", "backstroke", "breaststroke"]
    distances = [1500, 1000, 500]
    times = [17.45, 15.20, 12.88]

    for swim_id, date, style, distance, time in zip(
        range(1, len(dates) + 1), dates, styles, distances, times
    ):
        print(
            f"Заплыв #{swim_id}: {date.isoformat()} {style} "
            f"{distance} м {time} мин"
        )

    store.add_favorite(1)
    store.add_favorite(3)
    print("Избранные:", store.favorites())

    store.remove_favorite(1)
    print("Избранные:", store.favorites())

    print("Заплыв #3 в избранном:", store.is_favorite(3))


if __name__ == "__main__":
    demo()
