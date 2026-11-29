"""Lance le jeu de billes sur le réseau wifi local.

Utilisation : double-cliquer sur « Lancer le jeu.bat » (ou : python serveur.py)
Puis ouvrir l'adresse affichée sur la tablette / le téléphone (même wifi).
"""
import functools
import http.server
import os
import socket
import socketserver
import sys

# usage : python serveur.py [port] [dossier]   (ex : python serveur.py 8081 3d)
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[2] if len(sys.argv) > 2 else "")


def ip_locale():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))  # n'envoie rien, sert juste à trouver l'IP wifi
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


class Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


socketserver.TCPServer.allow_reuse_address = True
handler = functools.partial(Silencieux, directory=DOSSIER)
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), handler) as httpd:
    print()
    print("  Les Billes sont lancees !" + ("  (version 3D)" if PORT == 8081 else ""))
    print()
    print(f"  Sur cet ordinateur :  http://localhost:{PORT}")
    print(f"  Sur la tablette    :  http://{ip_locale()}:{PORT}")
    print()
    print("  (meme reseau wifi. Fermer cette fenetre pour arreter)")
    print()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
