# pylint: disable=all
from model.main_adress import Adress
from model.main_user import User

user = User(
    name='Aline',
    cpf='37324735894',
    age=37,
    email='linianholete@gmail.com',
    birth_date='1989-01-13',
    mother_name='Zenilda',
    adress=Adress(
        street='Rua Inacio Manuel Alvares',
        number=816,
        complement='Casa',
        neighborhood='Jardim ester',
        city='São Paulo',
        state='SP',
        zip_code='05372111'
    )
)
print(user)

# %%
numbers = [7, 8, 9, 10, 5, 4]

# for version 1
for idx in range(len(numbers)):
    if numbers[idx] == 8:
        numbers.pop(idx)
        break
numbers

# %%
numbers = [7, 8, 9, 10, 5, 4]

for idx, num in enumerate(numbers):
    if num == 4:
        numbers.pop(idx)
        break
numbers