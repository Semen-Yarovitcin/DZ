import model

class MusicPresenter:
    def __init__(self):
        self.storage = model.music_data

    def get_genres(self):
        return list(self.storage.keys())

    def get_tracks(self, genre_key):
        return self.storage.get(genre_key, [])

    def format_track(self, genre_key, index):
        try:
            track = self.storage[genre_key][index]
            return (
                f"{track.title()} - {track.artist()}\n"
                f"Жанр: {track.genre()}\n"
                f"Длительность: {track.duration_str()}"
            )
        except (KeyError, IndexError):
            return "Трек не найден."