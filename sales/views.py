from django.shortcuts import render
from .data_loader import load_sales_data
from .analyzer import SalesAnalyzer


def report(request):
    """
    Представление для отображения отчёта по продажам.
    Загружает данные из Excel, анализирует их и передаёт в шаблон.
    """
    # Шаг 1. Загрузка данных из Excel
    df = load_sales_data()

    # Шаг 2. Обработка ошибки загрузки
    if df is None:
        return render(
            request,
            'sales/error.html',
            {
                'error': 'Не удалось загрузить данные из Excel. Проверьте файл data/sales_data.xlsx'
            }
        )

    # Шаг 3. Создание анализатора и выполнение расчётов
    analyzer = SalesAnalyzer(df)

    context = {
        # Суммарные продажи по городам (таблица: city, amount)
        'city_sales': analyzer.total_by_city().to_dict('records'),

        # Топ-5 продуктов по продажам (таблица: product, amount)
        'top_products': analyzer.top_products(n=5).to_dict('records'),

        # Продажи по месяцам (таблица: month, amount)
        'monthly': analyzer.monthly_sales().to_dict('records'),
    }

    # Шаг 4. Рендеринг шаблона с данными
    return render(request, 'sales/report.html', context)
