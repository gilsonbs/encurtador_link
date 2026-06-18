from flask import Flask, request, redirect

app = Flask(__name__)
urls_salvas = {}

def gerar_codigo_aleatorio():
    import random
    import string
    caracteres = string.ascii_letters + string.digits
    while True:
        codigo = "".join(random.choice(caracteres) for _ in range(5))
        if codigo not in urls_salvas:
            return codigo

@app.route("/", methods=["GET", "POST"])
def pagina_inicial():
    url_encurtada = None
    if request.method == "POST":
        url_original = request.form.get("url_longa")
        if url_original:
            if not url_original.startswith(("http://", "https://")):
                url_original = "https://" + url_original
            codigo = gerar_codigo_aleatorio()
            urls_salvas[codigo] = url_original
            url_encurtada = request.host_url + codigo

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Encurtador de URLs em Python</title>
        <style>
            body {{ font-family: Arial, sans-serif; text-align: center; margin-top: 100px; background-color: #f4f4f9; }}
            .container {{ background: white; padding: 30px; border-radius: 8px; display: inline-block; box-shadow: 0px 4px 10px rgba(0,0,0,0.1); }}
            input[type="text"] {{ padding: 10px; width: 300px; border: 1px solid #ccc; border-radius: 4px; }}
            input[type="submit"] {{ padding: 10px 20px; background-color: #28a745; color: white; border: none; border-radius: 4px; cursor: pointer; }}
            .resultado {{ margin-top: 20px; font-size: 18px; color: #0056b3; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>✂️ Encurtador de URLs Simples</h2>
            <form method="post">
                <input type="text" name="url_longa" placeholder="Cole seu link longo aqui..." required>
                <input type="submit" value="Encurtar">
            </form>
            {f'<div class="resultado"><strong>Link Encurtado:</strong> <a href="{url_encurtada}" target="_blank">{url_encurtada}</a></div>' if url_encurtada else ''}
        </div>
    </body>
    </html>
    """

@app.route("/<codigo_url>")
def redirecionar(codigo_url):
    if codigo_url in urls_salvas:
        return redirect(urls_salvas[codigo_url])
    return "<h1>❌ Link não encontrado!</h1>", 404

if __name__ == "__main__":
    print("Iniciando o servidor web...")
    app.run(debug=True, port=5000)
