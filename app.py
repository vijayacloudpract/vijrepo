from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
        <head>
            <title>Flask App</title>
        </head>
        <body>
            <h1>Welcome to My Flask App</h1>
            <p>This app is deployed using Render.</p>
            <img src="flowerr.png" width="300">
        </body>
    </html>
    '''

if __name__ == '__main__':
    app.run()