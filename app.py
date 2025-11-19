from flask import Flask, request, jsonify, render_template
from difflib import SequenceMatcher
import re
from explicacoes import explicacoes      # banco técnico
from dia_a_dia import respostas_dia_a_dia  # banco cotidiano

app = Flask(__name__)

# --------------------------
# Contexto das sessões
# --------------------------
sessoes = {}

# --------------------------
# Função de similaridade fuzzy
# --------------------------
def similar(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

# --------------------------
# Normaliza mensagem
# --------------------------
def normalizar(texto):
    texto = texto.lower()
    texto = (texto.replace("á","a").replace("à","a").replace("â","a").replace("ã","a")
              .replace("é","e").replace("ê","e")
              .replace("í","i")
              .replace("ó","o").replace("ô","o").replace("õ","o")
              .replace("ú","u")
              .replace("ç","c"))
    texto = re.sub(r"[^a-z0-9\s]", "", texto)
    return texto

# --------------------------
# Busca tópico técnico
# --------------------------
def buscar_topico_tecnico(msg):
    msg_norm = normalizar(msg)
    melhor = None
    score = 0
    for topico, dados in explicacoes.items():
        gatilhos = dados.get("gatilhos", [topico])
        for g in gatilhos:
            s = similar(msg_norm, normalizar(g))
            if s > score:
                score = s
                melhor = topico
    return melhor, score

# --------------------------
# Busca frase do dia a dia
# --------------------------
def buscar_dia_a_dia(msg):
    msg_norm = normalizar(msg)
    for pergunta, dados in respostas_dia_a_dia.items():
        for gatilho in [pergunta] + dados.get("gatilhos", []):
            s = similar(msg_norm, normalizar(gatilho))
            if s >= 0.55:
                return dados.get("respostas", ["Não sei responder 😅"])
    return None

# --------------------------
# Rota principal
# --------------------------
@app.route("/")
def index():
    return render_template("chat.html")

# --------------------------
# Rota de chat
# --------------------------
@app.route("/chat", methods=["POST"])
def chat():
    user_id = "default_user"  # Para testes; no futuro, use sessão real
    msg = request.form.get("mensagem", "").strip()
    if not msg:
        return jsonify({"resposta": "❗ Digite algo, por favor."})

    # 1️⃣ Verifica se já existe um contexto técnico
    if user_id in sessoes:
        topico_atual = sessoes.pop(user_id)
        bloco = explicacoes.get(topico_atual, {})
        resposta = bloco.get("descricao", "Não sei sobre isso 😅")
        return jsonify({"resposta": resposta})

    # 2️⃣ Verifica dia a dia
    respostas_dd = buscar_dia_a_dia(msg)
    if respostas_dd:
        return jsonify({"resposta": respostas_dd[0]})

    # 3️⃣ Verifica tópico técnico
    topico, score = buscar_topico_tecnico(msg)
    if score >= 0.55:
        # Salva contexto para a próxima pergunta
        sessoes[user_id] = topico
        return jsonify({"resposta": f"Você quer saber sobre {topico}? Pergunte mais especificamente!"})

    # 4️⃣ Fallback
    return jsonify({"resposta": "❗ Não sei responder isso, mas tô aprendendo!"})

# --------------------------
# Roda app
# --------------------------
if __name__ == "__main__":
    app.run(debug=True)