def city_country(city, country, population=''):
    if population:
        output = f"{city}, {country} - Population {population}"
    else:
        output = f"{city}, {country}"
    return output.title()