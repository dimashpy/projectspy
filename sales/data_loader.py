import pandas as pd

def load_sales_data():
    try:
        df = pd.read_excel('data/sales_data.xlsx')
        # Переименовываем столбцы для удобства работы в шаблонах
        df.columns = [
            'city',        # Город
            'product',     # Вид продукта
            'amount',      # Сумма продаж
            'month'        # Месяц
        ]
        return df
    except Exception as e:
        print(f"Ошибка загрузки данных: {e}")
        return None