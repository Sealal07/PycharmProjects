import re

# re.search(pattern, text) -первое совпадение
# re.findall(pattern, text)-все совпадения (в виде списка)
# re.sub(pattern, replacement, text)

# s = 'Сегодня 25 апреля 2023 года'
# pattern = r'\d+'
# matches = re.findall(pattern, s)
# print(matches)

# text = ('Мой телеграм - @username. '
#         'Но лучше свяжитесь со мной по email: '
#         'user@example.com или support@domain.org')
# pattern = r'[\w.-]+@[\w.-]+\.\w+'
# print(re.findall(pattern, text))

text = 'Серверы доступны по адресам: 192.168.1.1, 256.256.256.256, 127.0.0.1, 0.0.0.0, 300.300.300.300'
pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

ip_address = re.findall(pattern, text)
print(ip_address)
valid_ips = []
for ip in ip_address:
    parts = ip.split('.')
    valid = True
    for part in parts:
        if not (0 <= int(part) <= 255):
            valid = False
            break
    if valid:
    # if all(0<= int(part) <= 255 for part in parts):
        valid_ips.append(ip)
print(valid_ips)