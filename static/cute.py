from flask import Flask, render_template
from livereload import Server
app = Flask(__name__)

app.config['TEMPLATES_AUTO_RELOAD'] = True
@app.route("/")
def home():
    return render_template('index.html')
@app.route("/entry")
def entry():
    return render_template("entry-list.html")

if __name__ == "__main__":
    server = Server(app.wsgi_app)
    # Watch your templates and static folders for changes
    server.watch('index.html')
    server.watch('style.css')
    app.run(debug=True, host='0.0.0.0', port=5000)
