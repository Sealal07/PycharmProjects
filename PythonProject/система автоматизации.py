# http
# https://example.com?utm_source=yandex&utm_medium=cpc&utm_campaign=name
import urllib.parse
import datetime
import random
import math
from random import choice


def generate_utm():
    '''генератор utm-меток'''
    base_url = input('Введите базовый URL: ')
    source = input('Введите utm-source: ')
    medium = input('Введите utm-medium: ')
    campaign = input('Введите utm-campaign: ')
    if base_url.strip() == '':
        base_url = input('Введите базовый URL еще раз: ')
    if source.strip() == '':
        source = input('Введите utm-source еще раз: ')
    if medium.strip() == '':
        medium = input('Введите utm-medium еще раз: ')
    if campaign.strip() == '':
        campaign = input('Введите utm-campaign еще раз: ')
    params = {
        'utm-source': source,
        'utm-medium': medium,
        'utm-campaign': campaign
    }
    # автоматическая сборка ссылки
    url_parts = list(urllib.parse.urlparse(base_url))
    query = urllib.parse.urlencode(params)
    url_parts[4] = query
    full_url = urllib.parse.urlunparse(url_parts)
    print(f'Готовая ссылка: {full_url}')
    with open('campaign_history.txt', 'a') as f:
        date_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f'[{date_str}] {full_url}\n')
    print('ссылка сохранена')

# generate_utm()

def metrik_calculate():
    '''калькулятор unit экономики'''
    budget = float(input('рекламный бюджет: '))
    clicks = int(input('количество кликов '))
    orders = int(input('количество заказов '))
    revenue = float(input('общая выручка '))

    cpc = budget / clicks if clicks > 0 else 0
    cr = (orders / clicks) *100 if clicks > 0 else 0
    cac = budget / orders  if orders > 0 else 0
    roi = ((revenue-budget)/budget) *100 if budget > 0 else 0
    print('результаты:')
    print(f'CPC: {cpc} руб.')
    print(f'CR: {cr} %')
    print(f'CAC: {cac} руб.')
    print(f'ROI: {roi} %')

def a_b_stat():
    '''A/B тестирование'''
    prob_a = float(input('ожидаемая конверсия в 2(в %): '))/100
    prob_b = float(input('ожидаемая конверсия в 2(в %): '))/100
    trial = 1000
    # cимулятор кликов
    click_a = sum(1 for _ in range(trial) if random.random() < prob_a)
    click_b = sum(1 for _ in range(trial) if random.random() < prob_b)
    cr_a = click_a / trial
    cr_b = click_b / trial
    # рассчет стандартной ошибки
    se_a = math.sqrt((cr_a * (1-cr_a))/trial)
    se_b = math.sqrt((cr_b * (1-cr_b))/trial)
    diff = abs(cr_a - cr_b)
    if diff > (se_a + se_b):
        print('Вердикт: разница значима!')
    else:
        print('Нужно больше данных, разница случайна')

def show_history():
    '''просмотр истории ссылок'''
    print("\n История utm меток")
    with open('campaign_history.txt', 'r', encoding='utf-8') as f:
        print(f.read())

def main():
    '''главное меню'''
    while True:
        print('\n------Система автоматизации маркетинга------')
        print('1. Создать UTM-ссылку')
        print('2. Рассчитать unit-экономику')
        print('3. Запустить A/B тест')
        print('4. Посмотреть историю ссылок')
        print('5. Выход')
        choice = int(input('Выберите действие: '))
        if choice == 1:
            generate_utm()
        elif choice == 2:
            metrik_calculate()
        elif choice == 3:
            a_b_stat()
        elif choice == 4:
            show_history()
        elif choice == 5:
            break
        else:
            print('неверный ввод, попробуй еще раз')
main()
