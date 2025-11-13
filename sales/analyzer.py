import pandas as pd

class SalesAnalyzer:
    def __init__(self, df):
        """
        Инициализация анализатора с DataFrame.
        :param df: pandas.DataFrame с колонками: city, product, amount, month
        """
        self.df = df

    def total_by_city(self):
        """
        Суммирует продажи по городам.
        :return: DataFrame с колонками city, amount (суммарные продажи по городу)
        """
        return self.df.groupby('city')['amount'].sum().reset_index()

    def top_products(self, n=5):
        """
        Возвращает топ-N продуктов по суммарным продажам.
        :param n: количество продуктов в топе (по умолчанию 5)
        :return: DataFrame с колонками product, amount (отсортирован по убыванию)
        """
        return (
            self.df.groupby('product')['amount']
            .sum()
            .sort_values(ascending=False)
            .head(n)
            .reset_index()
        )

    def monthly_sales(self):
        """
        Суммирует продажи по месяцам.
        :return: DataFrame с колонками month, amount (суммарные продажи за месяц)
        """
        return self.df.groupby('month')['amount'].sum().reset_index()