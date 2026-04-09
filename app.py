from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/')
def home():
    return 'Dox Bot API работает. Используй /api/search?q=запрос'

@app.route('/api/search')
def search():
    q = request.args.get('q')
    if not q:
        return jsonify({'error': 'укажи q параметр'})
    
    # Поиск на доксбине
    try:
        url = f'https://doxbin.net/search?query={q}'
        headers = {'User-Agent': 'Mozilla/5.0'}
        r = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')
        # Простой парсинг (адаптируй под структуру доксбина)
        results = soup.select('.dox-entry, .result-item')
        if results:
            text = results[0].get_text()[:500]
        else:
            text = 'Ничего не найдено'
    except Exception as e:
        text = f'Ошибка: {e}'
    
    return jsonify({'query': q, 'result': text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)