from pydantic import BaseModel,Field, ValidationError,field_validator


class Book(BaseModel):
    title: str
    author: str
    pages: int
    in_print: bool = True


# 1. Create a valid book
book1 = Book(
    title="1984",
    author="George Orwell",
    pages=328
)

# 2. Print each field
print(book1.title)
print(book1.author)
print(book1.pages)
print(book1.in_print)


# 3. Pass pages as a string
book2 = Book(
    title="1984",
    author="George Orwell",
    pages="328"
)

print(book2.pages)
print(type(book2.pages))

# =========================================================

class Product(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category: str = "general"


# 1. Create a valid product
product = Product(
    name="Laptop",
    price=999.99,
    quantity=5
)

# 2. Print using model_dump()
print(product.model_dump())


# 3. Try to create an invalid product
try:
    product2 = Product(
        name="Laptop",
        price=-10,
        quantity=5
    )

except ValidationError as e:
    print("Validation Error:")
    print(e)

# ============================================================
class Account(BaseModel):
    username: str
    email: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, value):
        if " " in value:
            raise ValueError("username cannot contain spaces")

        return value.lower()

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if "@" not in value:
            raise ValueError("email must contain @")

        return value


# Valid account
try:
    account = Account(
        username="Ayesha_K",
        email="ayesha@mail.com"
    )

    print(
        f"Valid: username={account.username} "
        f"email={account.email}"
    )

except ValidationError as e:
    print("Error:", e)


# Invalid account
try:
    account2 = Account(
        username="Ayesha K",
        email="ayesha@mail.com"
    )

except ValidationError as e:
    print("Error:", e.errors()[0]["msg"])    



# ===============================================

class Ingredient(BaseModel):
    name: str
    grams: float = Field(gt=0)


class Recipe(BaseModel):
    title: str
    servings: int = Field(gt=0)
    ingredients: list[Ingredient]
    notes: str = None


# -----------------------------
# 1. Create a recipe from dict
# -----------------------------

recipe_data = {
    "title": "Pasta",
    "servings": 2,
    "ingredients": [
        {"name": "Pasta", "grams": 300},
        {"name": "Tomato Sauce", "grams": 200},
        {"name": "Cheese", "grams": 150},
    ],
    "notes": "Cook pasta until soft."
}


recipe = Recipe.model_validate(recipe_data)


# -----------------------------
# 2. Print recipe information
# -----------------------------

print(f"{recipe.title} - {len(recipe.ingredients)} ingredients")


total_grams = sum(
    ingredient.grams
    for ingredient in recipe.ingredients
)

print(f"Total grams: {total_grams}")


# -----------------------------
# 3. Convert recipe to JSON
# -----------------------------

print(recipe.model_dump_json(indent=2))


# -----------------------------
# 4. Invalid recipe
# -----------------------------

bad_recipe = {
    "title": "Bad Pasta",
    "servings": 2,
    "ingredients": [
        {"name": "Pasta", "grams": 300},
        {"name": "Tomato Sauce", "grams": 0},
        {"name": "Cheese", "grams": 150},
    ]
}


try:
    Recipe.model_validate(bad_recipe)

except ValidationError as e:
    for err in e.errors():
        print(
            f"Error at {err['loc']}: {err['msg']}"
        )