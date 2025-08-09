import csv

with open('D:/OneDrive/Desktop/Python_Analyst/Pandas_Task_1/ratings.csv') as file:    

    reader = csv.DictReader(file)
    count = 0
    count_movies_strings = 0
    max_movieId = 0
    
    dict_movieId = {}   

    counter = 0

    for row in reader:
      if row.get('rating') == '5.0':
        movieId = int(row.get('movieId'))
        dict_movieId.setdefault(movieId, 0)        
        dict_movieId[movieId] += 1
      
print('Фильм, которому выставлено максимальное количество оценок 5.0:', max(dict_movieId.values()))

print('movieId этого фильма', max(dict_movieId, key=dict_movieId.get))

with open('D:/OneDrive/Desktop/Python_Analyst/Pandas_Task_1/movies.csv') as csvfile:
   reader = csv.DictReader(csvfile)
   for row in reader:
      if int(row.get('movieId')) == max(dict_movieId, key=dict_movieId.get):
         print('Название фильма:', row.get('title'))