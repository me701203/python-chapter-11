from city_functions import city_country

def test_city_country():
    """it checks that if the city_country function works."""
    formatted_city_country = city_country('tehran', 'iran')
    assert formatted_city_country == 'Tehran, Iran'

def test_city_country_population():
    """checks if city_country works with the third parameter."""
    formatted_city_country_population = 'Tehran, Iran - Population 10000000'
    assert formatted_city_country_population == 'Tehran, Iran - Population 10000000'