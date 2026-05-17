from animal import Animal, Cat, Dog


my_cat = Cat("fluffy")
my_dog = Dog("Rex")

neighbor_dog = Dog("chilly")

my_dog.dog_sees(neighbor_dog)
my_dog.dog_sees(my_cat)

my_cat.cat_sees(my_dog)