import pandas as pd


def pandas_task_1_ratings():
    """
    Задание 1
    Определите, какому фильму было выставлено больше всего оценок 5.0
    """
    ratings = pd.read_csv('ratings.csv')
    movies = pd.read_csv('movies.csv')
    ratings_and_movies = ratings.merge(movies, on='movieId', how='left')
    print(ratings_and_movies[(ratings_and_movies['rating']==5.0)]['title'].value_counts().head(10).to_string())
    

def pandas_task_2_baltika_electricity():
    """    
    Задание 2
    По данным файла power.csv посчитайте суммарное потребление стран Прибалтики (Латвия, Литва и Эстония)
    категорий 4, 12 и 21 за период с 2005 по 2010 год. 
    Не учитывайте в расчётах отрицательные значения quantity.
    """
    power = pd.read_csv('power.csv')
    print(len(power['country'].unique()))
    filtered_countries = power[(power['country']=='Lithuania') | (power['country']=='Estonia') | (power['country']=='Latvia')]
    filtered_countries_step_2 = filtered_countries[(filtered_countries['year'] >= 2005) & (filtered_countries['year'] <= 2010)]
    filtered_countries_step_3 = filtered_countries_step_2[(filtered_countries_step_2['category']==4) | (filtered_countries_step_2['category']==12) | (filtered_countries_step_2['category']==21)]
    filtered_countries_step_4 = filtered_countries_step_3[(filtered_countries_step_3['quantity']>=0)]
    filtered_countries_step_4_calculate = filtered_countries_step_4['quantity'].sum()
    print('Суммарное потребление энергии прибалтийскими странами за 2005 - 2010 годы:', filtered_countries_step_4_calculate, 'ГВт*ч')


def pandas_task_3_html_table():
    """
    Задание 3
    Выберите страницу любого сайта с табличными данными. 
    Импортируйте таблицы в pandas DataFrame. 
    Вы можете взять любые страницы.
    """
    python_strings = pd.read_html('https://pythonworld.ru/tipy-dannyx-v-python/stroki-funkcii-i-metody-strok.html', attrs={'class':'docutils'}, encoding='utf-8')
    print(python_strings)


def print_table(filename_csv: str, raws_number=5):
    """
    Выводит на экран таблицу из файла .csv, который указывается первым параметром
    Второй параметр указывает, сколько строк файла вывести на экран
    """
    print(pd.read_csv(filename_csv).head(raws_number).to_string())



pandas_task_1_ratings()
print()
pandas_task_2_baltika_electricity()
print()
pandas_task_3_html_table()
