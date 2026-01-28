from flask import Flask

app = Flask(__name__)   

@app.route('/')
def home():
    return "<p>Welcome to the Advanced Python Page!</p>"     


app.run()