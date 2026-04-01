from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime
import os

app = Flask(__name__, static_folder='.', template_folder='.')

DATA_FILE = os.path.join('storage', 'data.json')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/message', methods=['GET', 'POST'])
def message():
    if request.method == 'POST':
        username = request.form.get('username')
        message_text = request.form.get('message')

        # Загружаем существующие данные
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        # Добавляем новое сообщение
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
        data[timestamp] = {
            "username": username,
            "message": message_text
        }

        # Сохраняем в файл
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return redirect(url_for('read'))

    return render_template('message.html')


@app.route('/read')
def read():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    html = "<h1>All Messages</h1>"
    html += '<a href="/">Home</a> | <a href="/message">Send message</a><br><br>'
    if not data:
        html += "<p>No messages yet.</p>"
    else:
        for timestamp, msg in data.items():
            html += f"<p><b>{msg['username']}</b> ({timestamp}): {msg['message']}</p>"
    return html


@app.errorhandler(404)
def not_found(e):
    return render_template('error.html'), 404


if __name__ == '__main__':
    app.run(port=3000, debug=True)git add 