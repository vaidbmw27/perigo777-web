from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)

# Configuração do Banco de Dados
def init_db():
    conn = sqlite3.connect('perigo777.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS historico 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, cor TEXT, horario TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/historico', methods=['GET', 'POST'])
def gerenciar_historico():
    conn = sqlite3.connect('perigo777.db')
    cursor = conn.cursor()
    if request.method == 'POST':
        dados = request.json
        cursor.execute("INSERT INTO historico (cor, horario) VALUES (?, ?)", (dados['cor'], dados['horario']))
        conn.commit()
        conn.close()
        return jsonify({"status": "sucesso"})
    
    cursor.execute("SELECT cor, horario FROM historico")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([{"c": r[0], "t": r[1]} for r in rows])

if __name__ == "__main__":
    import os
    # O Render fornece a porta automaticamente nesta variável
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
