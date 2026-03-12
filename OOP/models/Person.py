class Person:
  def __init__(self, name, age, job_title):
    self.name = name.title()
    self.age = age
    self.job_title = job_title.title()

  def __str__(self):
    return f'Person\n Name:{self.name} \n Age: {self.age} years old \n Job Title: {self.job_title}'
  
  def birthday(self):
    self.age += 1

  def gretting(self):
    return f"Hello, my name is {self.name} I'm {self.age} years old and I'm a {self.job_title}"
  

hermerson = Person("hermerson araujo", 30, "software engineer")

print(hermerson.gretting())

hermerson.birthday()

print(hermerson.gretting())
