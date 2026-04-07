import abc

class Track(abc.ABC):
    def __init__(self, title, artist, duration):
        self._title = title
        self._artist = artist
        self._duration = duration  # в секундах

    def title(self):
        return self._title

    def artist(self):
        return self._artist

    def duration(self):
        return self._duration

    def duration_str(self):
        minutes = self._duration // 60
        seconds = self._duration % 60
        return f"{minutes}:{seconds:02d}"

    @abc.abstractmethod
    def genre(self):
        pass

class RockTrack(Track):
    def genre(self):
        return "Rock"

class PopTrack(Track):
    def genre(self):
        return "Pop"

class JazzTrack(Track):
    def genre(self):
        return "Jazz"

# база треков (изменён формат)
music_data = {
    "rock": [
        RockTrack("Bohemian Rhapsody", "Queen", 354),
        RockTrack("Smells Like Teen Spirit", "Nirvana", 301),
        RockTrack("Hotel California", "Eagles", 390)
    ],
    "pop": [
        PopTrack("Over My Dead Body", "Drake", 194),
        PopTrack("Blinding Lights", "The Weeknd", 200),
        PopTrack("P.Y.T", "Michael Jackson", 233)
    ],
    "jazz": [
        JazzTrack("So What", "Miles Davis", 545),
        JazzTrack("Take Five", "Dave Brubeck", 324),
        JazzTrack("Feeling Good", "Nina Simone", 170)
    ]
}