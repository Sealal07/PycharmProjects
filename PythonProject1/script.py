import requests as rq
import pandas as pd
import whois
import ssl
import socket
from datetime import datetime
from plyer import notification
# pip install requests pandas whois plyer


SECURITY_CHECKS = {
    "Content-Security-Policy": "Защита от подмены контента (маркетинговый взлом)",
    "Strict-Transport-Security": "Принудительный HTTPS (влияет на SEO)",
    "X-Frame-Options": "Защита от кликджекинга (защита конверсий)"
}

def check_ssl(hostname):
    """Для проверки срока действия SSL-сертификата сайта"""
    try:
    #безопасный контекст для проверки
        context = ssl.create_default_context()
        with socket.create_connection((hostname, 443), timeout=3) as sock:
    #         оборачиваем соединение в защищенный SSL-слой
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert() # получаем сертификат
                expiry_date = datetime.strptime(cert["notAfter"], '%b %d %H:%M:%S %Y %Z')
                days_left = (expiry_date - datetime.now()).days
                return days_left # количество дней до окончания действия сертификата
    except:
        return "ERROR/No SSL"

def get_brand_info(domain):
    """Для анализа возраста домена через БД WHOIS"""
    try:
        # запрашиваем инф-ию о домене у регистратора
        w = whois.whois(domain)
        created = w.creation_date #дата создания домена
        if isinstance(created, list): created = created[0]
        return created.strftime('%Y-%m-%d') if created else 'N/A'
    except:
        return "UNKNOWN" #если данные WHOIS закрыты или недоступны

def run_audit(url):
    '''анализ: собирает все проверки для одного url'''
    # https://example.com/edddd
    clean_url = url.replace("https://", "").replace("http://", "").split('/')[0]
    report = {"Сайт": url, "Дата проверки:": datetime.now().strftime("%Y-%m-%d")}

    # ЭТАП1: технический аудит (HTTP-заголовки)
    try:
        res = rq.get(url, timeout=5) #заходим на сайт
        for header, desc in SECURITY_CHECKS.items():
            report[header] = "+OK" if header in res.headers else "xРИСК"
    except:
        report["Status"] = "Сайт недоступен"

    #ЭТАП2: SSL аудит
    report["Дней до истечения SSL"] = check_ssl(clean_url)

    #ЭТАП3: WHOIS аудит
    report['Дата регистрации'] = get_brand_info(clean_url)
    return report

def main():
    try:
        with open('target.txt', 'r') as f:
            sites = [line.strip() for line in f if line.strip()]
        results = [run_audit(s) for s in sites]
        df = pd.DataFrame(results)
        df.to_excel('marketing_audit.xlsx', index=False)

        notification.notify(
            title='Аудит завершен',
            message='Отчет marketing_audit.xlsx готов к анализу',
            timeout=10
        )
    except FileNotFoundError:
        print('ошибка: файл не найден')

if __name__ == '__main__':
    main()
