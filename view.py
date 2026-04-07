import presenter
import os

class MusicView:
    def __init__(self):
        self.presenter = presenter.MusicPresenter()

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def pause(self):
        input("\nНажмите Enter...")

    def show_tracks(self, genre_key):
        while True:
            self.clear()
            tracks = self.presenter.get_tracks(genre_key)

            print(f"Жанр: {genre_key.upper()}\n")
            for i, t in enumerate(tracks, start=1):
                print(f"{i}. {t.title()}")

            print("0. Назад")

            try:
                choice = int(input("\nВыберите трек: "))
            except ValueError:
                continue

            if choice == 0:
                return

            if 1 <= choice <= len(tracks):
                self.clear()
                print(self.presenter.format_track(genre_key, choice - 1))
                self.pause()

    def run(self):
        while True:
            self.clear()
            genres = self.presenter.get_genres()

            print("=== Music Library ===\n")
            for i, g in enumerate(genres, start=1):
                print(f"{i}. {g}")

            print("0. Выход")

            try:
                choice = int(input("\nВыбор: "))
            except ValueError:
                continue

            if choice == 0:
                print("Выход из программы...")
                break

            if 1 <= choice <= len(genres):
                self.show_tracks(genres[choice - 1])