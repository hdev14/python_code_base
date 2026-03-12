class RestaurantReview:
  def __init__(self, client_name, rating, comment = ""):
    self.client_name = client_name.title()
    self.rating = rating
    self.comment = comment

  def __str__ (self):
    return f'{self.client_name} rated {self.rating} stars \n Comment: {self.comment}'