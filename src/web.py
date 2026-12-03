import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from src.analisador import analisar_texto

CORES_RISCO = {
    "ALTO": ("#b91c1c", "#fef2f2"),
    "MEDIO": ("#b45309", "#fffbeb"),
    "INCERTO": ("#374151", "#f3f4f6"),
    "BAIXO": ("#15803d", "#f0fdf4"),
}


def renderizar_pagina(texto_entrada: str = "", resultado: dict | None = None) -> str:
    bloco_resultado = ""
    if resultado:
        cor_borda, cor_fundo = CORES_RISCO.get(resultado["nivel_risco"], ("#374151", "#f9fafb"))
        sinais = (
            ", ".join(html.escape(s) for s in resultado["sinais_alerta"])
            if resultado["sinais_alerta"]
            else "Nenhum padrão de golpe detectado"
        )
        valor = html.escape(resultado["valor_identificado"] or "Não identificado")
        prazo = html.escape(resultado["prazo_identificado"] or "Não identificado")
        orientacao = html.escape(resultado["orientacao_soberana"])
        aviso = html.escape(resultado["aviso_limite_tecnico"])

        bloco_resultado = f"""
        <section style="margin-top: 24px; padding: 20px; border-left: 8px solid {cor_borda}; background: {cor_fundo}; border-radius: 8px;">
            <h2 style="margin-top: 0; color: {cor_borda};">Nível de Risco: {html.escape(resultado['nivel_risco'])}</h2>
            <p><strong>Sinais identificados:</strong> {sinais}</p>
            <p><strong>Valor mencionado:</strong> {valor} &nbsp;|&nbsp; <strong>Prazo/Data:</strong> {prazo}</p>
            <p style="font-size: 1.1rem; margin-top: 16px;"><strong>Orientação ao Usuário:</strong><br>{orientacao}</p>
            <p style="font-size: 0.9rem; color: #4b5563; margin-bottom: 0;"><em>Transparência: {aviso}</em></p>
        </section>
        """

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tradutor Cidadão — 100% Local</title>
</head>
<body style="font-family: system-ui, -apple-system, sans-serif; max-width: 760px; margin: 40px auto; padding: 0 20px; line-height: 1.6; color: #111827;">
    <header>
        <h1 style="margin-bottom: 4px;">Tradutor Cidadão e Detector de Riscos</h1>
        <p style="color: #4b5563; margin-top: 0;">Processamento 100% local no seu computador. Nenhuma mensagem sai deste dispositivo.</p>
    </header>
    <form method="POST" action="/">
        <label for="mensagem" style="display: block; font-weight: 600; margin-bottom: 8px;">Cole a mensagem, SMS ou cobrança abaixo:</label>
        <textarea id="mensagem" name="mensagem" rows="5" required style="width: 100%; font-size: 1rem; padding: 12px; border: 2px solid #9ca3af; border-radius: 8px; box-sizing: border-box;">{html.escape(texto_entrada)}</textarea>
        <button type="submit" style="margin-top: 12px; padding: 12px 24px; font-size: 1rem; font-weight: 600; background: #1d4ed8; color: #ffffff; border: none; border-radius: 8px; cursor: pointer;">Analisar Mensagem</button>
    </form>
    {bloco_resultado}
</body>
</html>"""


class ManipuladorTradutor(BaseHTTPRequestHandler):
    def do_GET(self):
        pagina = renderizar_pagina()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(pagina.encode("utf-8"))

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        corpo = self.rfile.read(tamanho).decode("utf-8")
        dados = parse_qs(corpo)
        mensagem = dados.get("mensagem", [""])[0]
        resultado = analisar_texto(mensagem) if mensagem.strip() else None
        pagina = renderizar_pagina(mensagem, resultado)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(pagina.encode("utf-8"))

    def log_message(self, format, *args):
        return


def iniciar_servidor(porta: int = 8000):
    servidor = HTTPServer(("127.0.0.1", porta), ManipuladorTradutor)
    print(f"Tradutor Cidadão rodando localmente em: http://127.0.0.1:{porta}")
    print("Pressione Ctrl + C no terminal para encerrar.")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor local encerrado com segurança.")
        servidor.server_close()


if __name__ == "__main__":
    iniciar_servidor()