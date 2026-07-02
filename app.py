try:
    from flask import Flask
except Exception:  # fallback for environments without flask installed
    class Flask:  # minimal stub to satisfy linters and simple runs
        def __init__(self, name):
            self.name = name
        def route(self, path):
            def decorator(f):
                return f
            return decorator


app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello, Simple Flask application'