class FoodItem: 
    def __init__(self, name, calories, protein, carbohydrates, fat):
        self.name = name
        self.calories = calories
        self.protein = protein
        self.carbohydrates = carbohydrates
        self.fat = fat

    def __str__(self):
        return f"{self.name} - {self.calories} kcal, {self.protein} g protein, {self.carbohydrates} g carbohydrates, {self.fat} g fat"

class Meal:
    def __init__(self, name):
        self.name = name
        self.food_items = []

    def add_food_item(self, food_item):
        self.food_items.append(food_item)

    def remove_food_item(self, food_item):
        self.food_items.remove(food_item)

    def count_total_calories(self):
        return sum(food_item.calories for food_item in self.food_items)

    def count_total_protein(self):
        return sum(food_item.protein for food_item in self.food_items)

    def count_total_carbohydrates(self):
        return sum(food_item.carbohydrates for food_item in self.food_items)

    def count_total_fat(self):
        return sum(food_item.fat for food_item in self.food_items)

    def __str__(self):
        if not self.food_items:
            return f"{self.name} - (no items)"
        return f"{self.name} - {self.count_total_calories()} kcal, {self.count_total_protein()} g protein, {self.count_total_carbohydrates()} g carbohydrates, {self.count_total_fat()} g fat\n" + '--------------------------------\n' + "\n".join(str(food_item) for food_item in self.food_items) + '\n' + '--------------------------------\n'


class DailyIntake:
    def __init__(self):
        self.meals = []

    def add_meal(self, meal):
        self.meals.append(meal)

    def remove_meal(self, meal):
        self.meals.remove(meal)

    def count_total_calories(self):
        return sum(meal.count_total_calories() for meal in self.meals)
    def count_total_protein(self):
        return sum(meal.count_total_protein() for meal in self.meals)
    def count_total_carbohydrates(self):
        return sum(meal.count_total_carbohydrates() for meal in self.meals)
    def count_total_fat(self):
        return sum(meal.count_total_fat() for meal in self.meals)

    def __str__(self):
        if not self.meals:
            return "No meals added for today"
        return f"Total calories: {self.count_total_calories()} kcal, Total protein: {self.count_total_protein()} g, Total carbohydrates: {self.count_total_carbohydrates()} g, Total fat: {self.count_total_fat()} g\n" + '--------------------------------\n' + "\n".join(str(meal) for meal in self.meals)

today = DailyIntake()

ham = FoodItem("ham", 100, 20, 0, 1)
cheese = FoodItem("cheese", 100, 20, 0, 1)
bread = FoodItem("bread", 100, 20, 0, 1)

breakfast = Meal("breakfast")
breakfast.add_food_item(ham)
breakfast.add_food_item(cheese)
breakfast.add_food_item(bread)

today.add_meal(breakfast)

rice = FoodItem("rice", 100, 2, 20, 0.1)
chicken = FoodItem("chicken", 100, 20, 0, 1)

lunch = Meal("lunch")
lunch.add_food_item(rice)
lunch.add_food_item(chicken)

today.add_meal(lunch)
print(today)
