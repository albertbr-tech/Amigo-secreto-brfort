from flask import Flask, request
import random
import os

app = Flask(__name__)

NOMES = [
    "Daniel", "Jamil", "SONIA", "LILIAN", "GIOVANNA", "PEDRO LUTFI",
    "PEDRO BERGES", "ESTER", "CIDA", "ELIAS", "RAFAELA",
    "RAFAELA TESSER", "LUCIANA", "LARISSA PIGNATA", "ALEXANDRE",
    "TALITA", "ALBERT", "FABIOLA", "ROSANA", "ROBERTO", "PAULO",
    "TARCIZIO", "MATHEUS", "FLAVIO", "RONALDO", "RENATO", "BRUNO",
    "LUANA", "KASSIA", "LARISSA", "GUSTAVO", "FERNANDA CHE",
    "KAILLAYNE", "EVINE", "BRUNA ARAUJO", "GISELE", "GABRIELLY",
    "CRISTIANE"
]

sorteio_realizado = False
mapa_sorteio = {}


def gerar_sorteio():
    while True:
        sorteados = NOMES.copy()
        random.shuffle(sorteados)
        valido = all(NOMES[i] != sorteados[i] for i in range(len(NOMES)))
        if valido:
            return {NOMES[i]: sorteados[i] for i in range(len(NOMES))}


@app.route("/", methods=["GET", "POST"])
def home():
    global sorteio_realizado, mapa_sorteio

    if request.method == "POST":
        nome_usuario = request.form.get("nome")

        if nome_usuario not in NOMES:
            return f"<h2>❌ O nome '{nome_usuario}' não está na lista!</h2>"

        if not sorteio_realizado:
            mapa_sorteio = gerar_sorteio()
            sorteio_realizado = True

        amigo = mapa_sorteio[nome_usuario]

        return f"""
        <h2>🎁 Amigo Oculto</h2>
        <h3>{nome_usuario}, seu amigo oculto é: <b>{amigo}</b></h3>
        """

    return """
    <h1>🎁 Sistema de Amigo Oculto (Modo ALEATÓRIO)</h1>

    <form method="POST">
        <label>Digite seu nome exatamente como na lista:</label><br>
        <input type="text" name="nome" required><br><br>

        <button type="submit">Ver meu Amigo Oculto</button>
    </form>

    <h3>📜 Participantes:</h3>
    <p>{}</p>
    """.format(", ".join(NOMES))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
