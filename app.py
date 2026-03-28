from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    now = datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>Hello App</title>
    <style>
        body {{
            font-family: sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
            background: #f0f4f8;
        }}
        h1 {{ color: #2d3748; font-size: 3rem; }}
        p  {{ color: #718096; font-size: 1.5rem; }}
    </style>
</head>
<body>
    <h1>Hello, Naoto!</h1>
    <p>{now}</p>
</body>
</html>'''

if __name__ == '__main__':
    app.run(debug=True)
