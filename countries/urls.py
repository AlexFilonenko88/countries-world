from django.urls import path
from . import views

app_name = 'countries'

urlpatterns = [
    path('', views.index, name='index'),
    path('<slug:country_slug>/', views.country_detail, name='country_detail'),
    path(
        '<slug:country_slug>/<slug:city_slug>/',
        views.city_detail,
        name='city_detail',
    ),
]
