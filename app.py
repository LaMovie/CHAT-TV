from flask import Flask, request, jsonify
import os
from flask_cors import CORS # Opcional si necesitas permitir peticiones cruzadas

app = Flask(__name__)
CORS(app) # Permite que GitHub Pages se comunique con tu Termux

CHAT_FILE = "chat.txt"

@app.route('/messages', methods=['GET', 'POST'])
def messages():
    if request.method == 'POST':
        user = request.json.get('user', 'Anónimo')
        msg = request.json.get('msg', '')
        
        with open(CHAT_FILE, "a", encoding="utf-8") as f:
            f.write(f"{user}: {msg}\n")
        return jsonify({"status": "ok"})
    
    msgs = open(CHAT_FILE, encoding="utf-8").read() if os.path.exists(CHAT_FILE) else ""
    return jsonify({"messages": msgs})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
    