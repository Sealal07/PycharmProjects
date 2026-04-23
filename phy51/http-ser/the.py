from http.server import (HTTPServer,
                         SimpleHTTPRequestHandler,
                          BaseHTTPRequestHandler)

class CustomHTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        html_content = '''
            <!DOCTYPE html>
            <html>
            <head></head>
            <body>
            <p>Пример работы сервера</p>
            <p>Текущий путь {path}</p>
            <p>Время на сервере: {time}</p>
            </body>
            </html>
        '''
        from datetime import datetime
        html_content = html_content.format(
            path=self.path,
            time=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
#         порядок отправки ответа
        self.send_response(200)
        self.send_header('Content-type',
                         'text/plain; charset="utf-8"')
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))

server = HTTPServer(('', 8000), CustomHTTPHandler)
print('http://localhost:8000/')
server.serve_forever()

# MIME - типы
# 1) text, image, application, audio
# 2) plain, html, json, css, javascript


class c(BaseHTTPRequestHandler):
    # Запрос (request)
    self.requestline = '"GET / HTTP/1.1" 200 -'
    self.command = 'GET'
    self.path = '/index.html'
    self.headers = 'заголовки запроса'
    self.rfile = 'поток для чтения запроса'
    # Ответ (response)
    self.wfile = 'поток для записи ответа'
    self.send_response('отправка кода ответа')
    self.send_header()
    self.end_headers()
    log_message()
    send_error()

class h(HTTPServer):
    server_adress = (host, port)
    handler_class = 'класс обработчик'
    serve_forever() = 'запускает бесконечный цикл обработки запросов'
    server_close() = 'корректно закроет сервер'

