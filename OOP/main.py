from models.Restaurant import Restaurant, RestaurantManager

def main():
  brumas = Restaurant("brumas", "fast food")
  brumas.switch_active()
  brumas.add_review("hermerson araujo", 5, "Great food and service!")
  brumas.add_review("hermerson araujo", 2, "Too much expensive for the quality.")
  brumas.add_review("hermerson araujo", 3)
  RestaurantManager.add_restaurant(brumas)
  RestaurantManager.add_restaurant(Restaurant("sabor real", "fast food"))
  RestaurantManager.add_restaurant(Restaurant("le fatia", "cafe"))

  RestaurantManager.list_restaurants()
  pass

if __name__ == "__main__":
  main()