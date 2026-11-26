"""Servidor do Acompanhamento PPAP (só biblioteca padrão do Python).

Uso:  python servidor.py            (porta 8080)
      python servidor.py 9000       (outra porta)

Todos acessam http://NOME-OU-IP-DESTE-PC:8080 e compartilham os mesmos dados,
gravados em dados\\dados.json (com backups automáticos em dados\\backup).
"""
import json, os, sys, shutil, threading, datetime
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

BASE = os.path.dirname(os.path.abspath(__file__))
PAGINA = os.path.join(BASE, "Acompanhamento PPAP.html")
PASTA = os.path.join(BASE, "dados")
ARQ = os.path.join(PASTA, "dados.json")
BKP = os.path.join(PASTA, "backup")
MAX_BACKUPS = 200
trava = threading.Lock()
os.makedirs(BKP, exist_ok=True)


def backup():
    if not os.path.exists(ARQ):
        return
    nome = datetime.datetime.now().strftime("dados_%Y%m%d_%H%M%S_%f.json")
    shutil.copy2(ARQ, os.path.join(BKP, nome))
    antigos = sorted(os.listdir(BKP))
    for f in antigos[:-MAX_BACKUPS]:
        os.remove(os.path.join(BKP, f))


class H(BaseHTTPRequestHandler):
    def _env(self, cod, corpo, tipo):
        self.send_response(cod)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        caminho = self.path.split("?")[0]
        if caminho in ("/", "/index.html"):
            with open(PAGINA, "rb") as f:
                self._env(200, f.read(), "text/html; charset=utf-8")
        elif caminho == "/dados-iniciais.js":
            arq = os.path.join(BASE, "dados-iniciais.js")
            corpo = open(arq, "rb").read() if os.path.exists(arq) else b""
            self._env(200, corpo, "application/javascript; charset=utf-8")
        elif caminho == "/api/dados":
            with trava:
                corpo = open(ARQ, "rb").read() if os.path.exists(ARQ) else b"null"
            self._env(200, corpo, "application/json; charset=utf-8")
        else:
            self._env(404, b"Nao encontrado", "text/plain")

    def do_PUT(self):
        if self.path.split("?")[0] != "/api/dados":
            return self._env(404, b"Nao encontrado", "text/plain")
        try:
            n = int(self.headers.get("Content-Length", 0))
            dados = json.loads(self.rfile.read(n).decode("utf-8"))
            if not isinstance(dados, list):
                raise ValueError("esperado uma lista")
        except Exception as e:
            return self._env(400, str(e).encode(), "text/plain")
        with trava:
            backup()
            tmp = ARQ + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(dados, f, ensure_ascii=False)
            os.replace(tmp, ARQ)
        self._env(200, b'{"ok":true}', "application/json")

    def log_message(self, fmt, *args):
        print(f"{self.client_address[0]} - {fmt % args}")


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    print(f"Acompanhamento PPAP rodando em http://localhost:{porta}  (Ctrl+C para parar)")
    ThreadingHTTPServer(("0.0.0.0", porta), H).serve_forever()
