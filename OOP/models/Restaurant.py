from models.RestaurantReview import RestaurantReview

class Restaurant:
  def __init__(self, name, category):
    self._name = name.title()
    self._category = category.upper()
    self._active = False
    self._reviews = []

  def __str__(self):
    return f'{self._name} | {self._category}'\
  
  @property
  def name(self):
    return self._name
  
  @property
  def category(self):
    return self._category
  
  @property
  def active(self):
    return '[X]' if self._active else '[ ]'
  
  def switch_active(self):
    self._active = not self._active

  def add_review(self, client_name, rating, comment = ""):
    review = RestaurantReview(client_name, rating, comment)
    self._reviews.append(review)

  @property
  def restaurant_review_rating(self):
    if not self._reviews:
      return 0
    total_rating = sum(review.rating for review in self._reviews)
    return round(total_rating / len(self._reviews), 1)

class RestaurantManager:
  restaurants = []
  def add_restaurant(restaurant):
    RestaurantManager.restaurants.append(restaurant)

  def list_restaurants():
    print('List of Restaurants \n')
    print(f'{"Name".ljust(10)} | {"Category".ljust(10)} | {"Rating".ljust(10)} | Active ')
    for restaurant in RestaurantManager.restaurants:
      print(f'{restaurant.name.ljust(10)} | {restaurant.category.ljust(10)} | {str(restaurant.restaurant_review_rating).ljust(10)} | {restaurant.active}')


# print(restaurant)
# print("\n")
# print(dir(restaurant))
# print("\n")
# print(vars(restaurant))

# cafeto = Restaurant("cafeto", "restaurant")
# RestaurantManager.add_restaurant(cafeto)
 

# print(restaurant.active)
# print(restaurant._active)
