def test_age_is_integer():
    # Тестовый набор данных 
    ages = [18, 25, 34, 60]

    for age in ages:
        assert type(age) is int, f"Возраст {age} должен быть целым числом"
        assert 0 <= age <= 120, f"Возраст {age} выходит за допустимые пределы"


def test_required_columns_not_empty():
    # Проверка, что обязательные поля не пустые
    user = {"name": "Иван", "age": 25}
    assert user["name"] is not None and len(user["name"]) > 0
    assert user["age"] is not None
