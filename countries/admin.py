from django.contrib import admin
from .models import City, Country


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'continent', 'population', 'capital')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('continent',)
    search_fields = ('name', 'capital')


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'population', 'founded')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('country__continent', 'country')
    search_fields = ('name', 'country__name')
    autocomplete_fields = ('country',)
