# исходные данные 
new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005'] #содержит задачи, которые по плану нужно протестировать до конца месяца. 
completed_tasks = ['task_002', 'task_012', 'task_006'] # уже завершенные в текущем месяце.

# Перенеси task_005 из списка new_tasks в список completed_tasks.
completed_tasks.append(new_tasks.pop(new_tasks.index('task_005')))
#task_007 удаляемо из списка new_tasks
new_tasks.remove('task_007')
#выводим последнюю задачу из списка new_tasks
print(new_tasks[-1])