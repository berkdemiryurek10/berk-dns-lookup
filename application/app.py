import os
import socket
import datetime
from flask import Flask, render_template_string, request, jsonify
import dns.resolver
from pymongo import MongoClient

app = Flask(__name__)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")

def get_db():
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
        return client["dns_records"]["queries"]
    except:
        return None

HTML = """
<!DOCTYPE html>
<html><body style='text-align:center; padding:50px;'>
<h2>DNS Lookup</h2>
<form method='POST'><input type='text' name='domain' required><button>Sorgula</button></form>
{% if domain %}<h3>{{ domain }}</h3><ul>{% for ip in ips %}<li>{{ ip }}</li>{% endfor %}</ul>{% endif %}
<p>DB Status: {{ status }}</p></body></html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    db = get_db()
    status = "Connected" if db is not None else "Disconnected"
    ips, domain = [], None
    if request.method == 'POST':
        domain = request.form.get('domain')
        try:
            ips = [r.to_text() for r in dns.resolver.resolve(domain, 'A')]
            if db is not None: db.insert_one({"domain": domain, "ips": ips, "time": datetime.datetime.utcnow()})
        except Exception as e: ips = [str(e)]
    return render_template_string(HTML, domain=domain, ips=ips, status=status)

@app.route('/health')
def health(): return jsonify(status="healthy"), 200

if __name__ == '__main__': app.run(host='0.0.0.0', port=5889)
