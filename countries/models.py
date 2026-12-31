from django.db import models


class Continent(models.TextChoices):
    EUROPE = 'Europe', 'Europe'
    ASIA = 'Asia', 'Asia'
    AFRICA = 'Africa', 'Africa'
    AMERICAS = 'Americas', 'Americas'
    OCEANIA = 'Oceania', 'Oceania'


class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    continent = models.CharField(
        max_length=50, choices=Continent.choices, db_index=True
    )
    population = models.CharField(max_length=50)
    capital = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'Countries'
        ordering = ['name']

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    country = models.ForeignKey(
        Country, on_delete=models.CASCADE, related_name='cities'
    )
    population = models.CharField(max_length=50)
    area = models.CharField(max_length=50)
    founded = models.CharField(max_length=50)
    history = models.TextField()
    photos = models.TextField(
        blank=True,
        help_text='Comma-separated image URLs',
    )

    class Meta:
        verbose_name_plural = 'Cities'
        ordering = ['name']

    def __str__(self):
        return f'{self.name}, {self.country.name}'
