 # http
 # https://example.com?utm_source=vk&utm_medium=cpc&utm_campaign=name
import urllib.parse
import datetime
import random
import math

def generate_utm():
    '''генерация utm-ссылки'''
    base_url = input('Введите базовый URL: ')
    source = input('Введите utm_source: ')
    medium = input('Введите utm_medium: ')
    campaign = input('Введите utm_campaign: ')
    params = {
        'utm_source': source,
        'utm_medium': medium,
        'utm_campaign': campaign
    }
    # автаматическая сборка корректного url
    url_parts = list(urllib.parse.urlparse(base_url))
    query = urllib.parse.urlencode(params)
    url_parts[4] = query
    full_url = urllib.parse.urlunparse(url_parts)
    print(f'\nГотовая ссылка: {full_url}')
    #запись в историю с датой
    with open('utm-history.txt', 'a', encoding='utf-8') as f:
        date_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f'[{date_str}] {full_url}\n')



def unit_calculate():
    '''калькулятор unit экономики'''
    budget = float(input('рекламный бюджет: '))
    clicks = int(input('количество кликов '))
    orders = int(input('количество заказов '))
    revenue = float(input('общая выручка '))

    cpc = budget / clicks if clicks > 0 else 0
    cr = (orders / clicks) * 100 if clicks > 0 else 0
    cac = budget / orders if orders > 0 else 0
    roi = ((revenue - budget) / budget) * 100 if budget > 0 else 0
    print('результаты:')
    print(f'CPC: {cpc} руб.')
    print(f'CR: {cr} %')
    print(f'CAC: {cac} руб.')
    print(f'ROI: {roi} %')

def a_b_test():
    '''a/b тестирование'''
    prob_a = float(input('ожидаемая конверсия варианта A в %: '))/100
    prob_b = float(input('ожидаемая конверсия варианта B в %: '))/100

    trails = 1000
    click_a = sum(1 for _ in range(trails) if random.random() < prob_a)
    click_b = sum(1 for _ in range(trails) if random.random() < prob_b)

    cr_a = click_a / trails
    cr_b = click_b / trails

    # Стандартная ошибка
    # SE = sqrt(p(1-p)/n)
    se_a = math.sqrt((cr_a * (1-cr_a))/trails)
    se_b = math.sqrt((cr_b * (1-cr_b))/trails)

    print('результат симуляции:')
    print(f'Вариант А: {click_a} конверсий, CR={cr_a:.2%}, Ошибка={se_a:.4f}')
    print(f'Вариант B: {click_b} конверсий, CR={cr_b:.2%}, Ошибка={se_b:.4f}')
    # вердикт
    diff = abs(cr_a-cr_b)
    if diff > (se_a+se_b):
        print('Вердикт: разница значима!')
    else:
        print('Нужно больше данных, разница случайна')

def analyze_and_planning():
    '''аналитика и планирование медиа контента'''
    print('1. Рассчитать вовлеченность (ER)')
    print('2. Рассчитать необходимый охват для цели по заказам')

    sub_choice = int(input('Выберите действие: '))
    if sub_choice == 1:
        reach = int(input('Введите охват поста: '))
        actions = int(input('Введите кол-во реакций(лайки, комменты, репосты,сохранения и тд) '))
        er = (actions / reach) * 100 if actions > 0 else 0
        print(f'\nВаш ER: {er:.2f}%')
        if er < 1:
            print('Вовлеченность низкая. Попробуйте сменить формат контента')
        else:
            print('Хороший результат. Пост зашел аудитории')
    elif sub_choice == 2:
        target_orders = int(input('сколько заказов вы хотите получить? '))
        current_cr = float(input('ваша текущая конверсия сайта в %: '))
        traffic = target_orders/current_cr
        print(f'Вам нужно привлечь {int(traffic)} пользователей')

def show_history():
    '''чтение истории utm-ссылок'''
    with open('utm-history.txt', 'r', encoding='utf-8') as f:
        print(f.read())

def main():
    while True:
        print('\nЛокальная система автоматизации маркетинга')
        print('1. Сгенерировать UTM-ссылку')
        print('2. Рассчитать метрики')
        print('3. Симуляция A/B тестирования')
        print('4. Вовлеченность и прогнозирование')
        print('5. История UTM-ссылок ')
        print('6. Выход')
        choice = int(input('Выберите действие: '))
        if  choice == 1:
            generate_utm()
        elif choice == 2:
            unit_calculate()
        elif choice == 3:
            a_b_test()
        elif choice == 4:
            analyze_and_planning()
        elif choice == 5:
            show_history()
        elif choice == 6:
            break
        else:
            print('неверный выбор. попробуй еще раз')

main()
