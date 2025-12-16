#исходные данные
time_str = '1h 45m,360s,25m,30m 120s,2h 60s'
#общее количество минут
total_minutes = 0 
# делаем преобразования в строке - удаляем все пробелы
time_str = time_str.replace(' ', '') #удаляем все пробелы в строке
# создаем список из временных отрезков
time_parts = time_str.split(',') # разбиваем строку на подстроки, получаем список 

#пробегаем по списку 
for i in range(0, len(time_parts)):
    part = time_parts[i]
    # если часы в элементе списка
    if 'h' in part:
        temp = part.replace('h', ' ')
        hours = int(temp.split()[0])
        total_minutes = total_minutes + hours * 60
        part = part.replace(str(hours) + 'h', '')

    # если минуты
    if 'm' in part:
        temp = part.replace('m', ' ')
        mins = int(temp.split()[0])
        total_minutes = total_minutes + mins
        part = part.replace(str(mins) + 'm', '')

    # секунды
    if 's' in part:
        temp = part.replace('s', ' ')
        secs = int(temp.split()[0])
        total_minutes = total_minutes + secs / 60

print(int(total_minutes))