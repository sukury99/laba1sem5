from http.server import BaseHTTPRequestHandler, HTTPServer

gpu_cards = {
    1: ['NVIDIA GeForce RTX 3060 Ti', '45000', 'Мощная среднеуровневая видеокарта для гейминга и работы'],
    2: ['AMD Radeon RX 6700 XT', '48000', 'Высокопроизводительная видеокарта для игровых ПК'],
    3: ['NVIDIA GeForce RTX 4080', '160000', 'Флагманская карта для максимальных настроек и профессиональных задач'],
    4: ['AMD Radeon RX 6900 XT', '90000', 'Высокая производительность и хорошее соотношение цена/качество'],
    5: ['NVIDIA GeForce GTX 1660', '20000', 'Бюджетная видеокарта для начинающих и лёгких задач']
}

site_title = "<h1>Магазин видеокарт</h1>"

class MyGPUStoreHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path

        if path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            response = site_title
            response += "<h2>Наши видеокарты:</h2>"
            response += "<ul>"
            for card_id, card_info in gpu_cards.items():
                response += f'<li><a href="/card/{card_id}">{card_info[0]}</a></li>'
            response += "</ul>"

            self.wfile.write(response.encode('utf-8'))

        elif path.startswith('/card/'):
            card_id_str = path[len('/card/'):]
            card_id = int(card_id_str)
            if card_id in gpu_cards:
                card_info = gpu_cards[card_id]
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()

                response = f"<h1>{card_info[0]}</h1>"
                response += f"<p>Цена: {card_info[1]} руб.</p>"
                response += f"<p>Описание: {card_info[2]}</p>"
                response += '<p><a href="/">Назад к списку видеокарт</a></p>'

                self.wfile.write(response.encode('utf-8'))
            else:
                self.send_error(404, "Видеокарта не найдена")



def run(http_server=HTTPServer, handler=BaseHTTPRequestHandler):
    httpd = http_server(('', 8000), handler)
    print("Сервер запущен на http://localhost:8000")
    httpd.serve_forever()

if __name__ == "__main__":
    run(HTTPServer, MyGPUStoreHandler)