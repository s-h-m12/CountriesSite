from django.shortcuts import render
from django.db.models import Q
from .models import Countries


def index(request):
    countries = Countries.objects.all()
    search_country = request.GET.get('q', '')
    if search_country:
        countries = countries.filter(
            Q(name__icontains=search_country) |
            Q(capital__icontains=search_country)
        )

    return render(request, 'index.html', {
        'countries': countries,
        'search_country': search_country,
    })

def filterer(request):
    countries = Countries.objects.all()

    # Получаем минимальное и максимальное значение населения
    min_population = request.GET.get('min_population', None)
    max_population = request.GET.get('max_population', None)

    # Фильтрация по диапазону населения
    if min_population:
        try:
            min_population = int(min_population)
            countries = countries.filter(population__gte=min_population)
        except (ValueError, TypeError):
            # Обработка неверного формата числа
            pass

    if max_population:
        try:
            max_population = int(max_population)
            countries = countries.filter(population__lte=max_population)
        except (ValueError, TypeError):
            # Обработка неверного формата числа
            pass

    return render(request, 'filterer.html', {
        'countries': countries,
        'min_population': min_population,
        'max_population': max_population
    })
