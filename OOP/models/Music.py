class Music:
  def __init__(self, name, artist, duration):
    self.name = name
    self.artist = artist
    self.duration = duration

  def __str__(self):
    return f'{self.name} by {self.artist} ({self.duration} minutes)'



turn_the_page = Music("Turn the Page", "Metallica", 5.20)


print(turn_the_page)
print("\n")
print(dir(turn_the_page))
print("\n")
print(vars(turn_the_page))
