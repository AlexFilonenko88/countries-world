from django.shortcuts import get_object_or_404, render
from .models import City, Continent, Country


def index(view_request):
    countries = Country.objects.all().order_by('name')
    continents_data = []
    for continent_key, continent_label in Continent.choices:
        continent_countries = [
            country for country in countries if country.continent == continent_key
        ]
        if continent_countries:
            continents_data.append(
                {
                    'label': continent_label,
                    'countries': continent_countries,
                }
            )
    context = {
        'continents': continents_data,
    }
    return render(view_request, 'countries/index.html', context)


def country_detail(view_request, country_slug):
    country = get_object_or_404(Country, slug=country_slug)
    cities = country.cities.all().order_by('name')
    context = {
        'country': country,
        'cities': cities,
    }
    return render(view_request, 'countries/country.html', context)


def city_detail(view_request, country_slug, city_slug):
    country = get_object_or_404(Country, slug=country_slug)
    city = get_object_or_404(City, slug=city_slug, country=country)
    photos_list = [p.strip() for p in city.photos.split(',') if p.strip()]
    context = {
        'country': country,
        'city': city,
        'photos_list': photos_list,
    }
    return render(view_request, 'countries/city.html', context)
