from django.test import TestCase
from django.urls import reverse

from .models import City, Continent, Country


class CountryPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.country = Country.objects.create(
            name='France',
            slug='france',
            continent=Continent.EUROPE,
            population='68.2 million',
            capital='Paris',
        )
        cls.city = City.objects.create(
            name='Lyon',
            slug='lyon',
            country=cls.country,
            population='522 000',
            area='47.9 km²',
            founded='43 BC',
            history='A historic city at the junction of the Rhône and Saône.',
            photos=(
                'https://example.test/lyon.jpg, '
                'https://example.test/old-town.jpg'
            ),
        )

    def test_index_lists_country(self):
        response = self.client.get(reverse('countries:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'France')

    def test_index_groups_countries_by_continent_and_links_to_country_pages(self):
        japan = Country.objects.create(
            name='Japan',
            slug='japan',
            continent=Continent.ASIA,
            population='124.5 million',
            capital='Tokyo',
        )

        response = self.client.get(reverse('countries:index'))

        self.assertEqual(
            {
                continent['label']: [
                    country.name for country in continent['countries']
                ]
                for continent in response.context['continents']
            },
            {'Europe': ['France'], 'Asia': ['Japan']},
        )
        self.assertContains(
            response,
            f'href="{reverse("countries:country_detail", args=[japan.slug])}"',
            html=False,
        )

    def test_country_page_lists_cities_alphabetically(self):
        City.objects.create(
            name='Bordeaux',
            slug='bordeaux',
            country=self.country,
            population='260 000',
            area='49.4 km²',
            founded='56 BC',
            history='A port city in southwestern France.',
        )

        response = self.client.get(
            reverse('countries:country_detail', args=[self.country.slug])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'France')
        self.assertContains(response, 'Europe')
        self.assertContains(response, '68.2 million')
        self.assertContains(response, 'Paris')
        self.assertEqual(
            [city.name for city in response.context['cities']],
            ['Bordeaux', 'Lyon'],
        )
        self.assertContains(
            response,
            f'href="{reverse("countries:city_detail", args=[self.country.slug, "bordeaux"])}"',
            html=False,
        )

    def test_city_page_displays_details(self):
        response = self.client.get(
            reverse(
                'countries:city_detail',
                args=[self.country.slug, self.city.slug],
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="{reverse("countries:country_detail", args=[self.country.slug])}"',
            html=False,
        )
        self.assertContains(response, '522 000')
        self.assertContains(response, '47.9 km²')
        self.assertContains(response, '43 BC')
        self.assertContains(response, 'A historic city at the junction')
        self.assertEqual(
            response.context['photos_list'],
            [
                'https://example.test/lyon.jpg',
                'https://example.test/old-town.jpg',
            ],
        )
        self.assertContains(response, 'src="https://example.test/lyon.jpg"')
        self.assertContains(
            response, 'src="https://example.test/old-town.jpg"'
        )

    def test_missing_pages_return_404(self):
        response = self.client.get(
            reverse('countries:country_detail', args=['missing'])
        )
        self.assertEqual(response.status_code, 404)

    def test_city_page_returns_404_for_missing_city_or_wrong_country(self):
        japan = Country.objects.create(
            name='Japan',
            slug='japan',
            continent=Continent.ASIA,
            population='124.5 million',
            capital='Tokyo',
        )
        requests = (
            ('france', 'missing-city'),
            (japan.slug, self.city.slug),
        )

        for country_slug, city_slug in requests:
            with self.subTest(country=country_slug, city=city_slug):
                response = self.client.get(
                    reverse(
                        'countries:city_detail',
                        args=[country_slug, city_slug],
                    )
                )
                self.assertEqual(response.status_code, 404)
