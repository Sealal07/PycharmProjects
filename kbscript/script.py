from bs4 import BeautifulSoup
import requests
import re
from urllib.parse import urlparse, urljoin

# ГЛОБАЛЬНЫЕ НАСТРОЙКИ
RED_FLAGS = {
    'facebook.net': 'Meta Pixel (Экстремистская организация в РФ)',
    'google-analytics.com': 'Google Analytics (Зарубежный сервис)',
    'tagmanager.google.com': 'Google Tag Manager',
    'twitter.com': 'Twitter',
    'hotjar.com': 'HotJar(Зарубежный сервис сбора данных)',
}

GREEN_FLAGS = {
    'mc.yandex.ru': 'Яндекс.Метрика',
    'top-fwz1.mail.ru': 'Top.Mail.ru',
    'vk.com': 'VK Pixel',
    'roistat.com': 'Roistat',
}

# Основная функция
def analyze_rf_marketing(url):
    print(f'Запуск аудита для {url}')
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'}
        response = requests.get(url, timeout=10, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

    #     БЛОК 1: АНАЛИЗ СКРИПТОВ
        print('[*] 1. Анализ трекеров')
        scripts = soup.find_all('script', src=True)
        found_red_flags = []
        found_green_flags = []

        for s in scripts:
            src = s['src'].lower()
            for key, name in RED_FLAGS.items():
                if  key in src:
                    found_red_flags.append(name)
            for key, name in GREEN_FLAGS.items():
                if key in src:
                    found_green_flags.append(name)
        if found_red_flags:
            print("🚩Найдены зарубежные сервисы")
            for item in set(found_red_flags):
                print(f"      -{item}")

        if found_green_flags:
            print("✅Найдены российские аналоги:")
            for item in set(found_green_flags):
                print(f"      -{item}")

        #   БЛОК 2: ПРОВЕРКА СОЦ СЕТЕЙ (ЗАПРЕЩЕННЫЕ РЕСУРСЫ)
        print('[*] 2. Проверка внешних ссылок на соцсети')
        links = soup.find_all('a', href=True)
        blocked_sites = ['instagram.com', 'twitter.com', 'facebook.com']

        found_blocked = [link['href'] for link in links
                         if any(b in link['href'] for b in blocked_sites)]

        if found_blocked:
            print(f'   ⚠Найдено {len(found_blocked)} ссылок')
            print(found_blocked)
            print("    Требуется удаление кнопок-ссылок")
        else:
            print("     ✅Ссылок не обнаружено")
        #   БЛОК 3: ПРОВЕРКА ЮРИДИЧЕСКОГО КОМПЛАЕНСА
        print('[*] 3. Наличие правовой документации (152-ФЗ)')
        policy_found = False
        for link in links:
            text = link.text.lower()
            if 'политика' in text or 'персональных данных' in text or 'privacy' in text or 'персональные данные' in text:
                print(f'   ✅Найдена ссылка на документ: {link['href']}')
                policy_found = True
                break
        if not policy_found:
            print('  🚨КРИТИЧЕСКАЯ ОШИБКА: Ссылка не найдена')

        # found_blocked = []
        # any_list = []
        # for link in links:
        #     for b in blocked_sites:
        #         if b in link['href']:
        #             any_list.append(b)
        #     if any(any_list):
        #         found_blocked.append(link['href'])


    except requests.exceptions.RequestException as e:
        print(f'❌Сетевая ошибка! Не удалось получить доступ к сайту {e}')
    except Exception as e:
        print(f'❌ Произошла ошибка пр анализе {e}')

if __name__ == '__main__':
    url_input = input('введите url сайта: ').strip()
    if url_input:
        analyze_rf_marketing(url_input)
    else:
        print('URL не введен')