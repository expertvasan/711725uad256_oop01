class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __repr__(self):
        count = len(self)
        label = "1 song" if count == 1 else f"{count} songs"
        return f"Playlist({self.name!r}, {label})"


p = Playlist("Chill")
p.add("Kesariya")
p.add("Ilahi")
p.add("Kun Faya Kun")

print(repr(p))
print(len(p), p[0], p[-1])
print(p[1:3])
print("Ilahi" in p, "Believer" in p)
for song in p:
    print(f"- {song}")
