import socket

from django.core.cache import cache
from django.db import connection
from django.http import HttpResponse

PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Django + Docker Compose</title>
<style>
body{{font-family:system-ui,sans-serif;background:#0a1f36;color:#dce6ef;display:grid;place-items:center;min-height:100vh;margin:0}}
.card{{background:#12365a;padding:2.5rem 3rem;border-radius:12px;max-width:640px;box-shadow:0 10px 30px rgba(0,0,0,.4)}}
h1{{margin-top:0}} .big{{font-size:2.4rem;font-weight:800;color:#53e3a6}}
.srv{{display:inline-block;background:#ffd43b;color:#0a1a2e;font-weight:800;padding:.2rem .8rem;border-radius:6px}}
small{{color:#8ca3b8}}
</style></head><body><div class="card">
<h1>Django + Docker Compose 🐳</h1>
<p>Réponse servie par : <span class="srv">{server}</span></p>
<p>Visites (compteur dans <b>Redis</b>) :</p>
<p class="big">{hits}</p>
<p>Base de données : <b>PostgreSQL</b><br><small>{db_version}</small></p>
<p><small>Recharge la page : le serveur alterne entre web1 et web2 (Nginx).</small></p>
</div></body></html>"""


def home(request):
    cache.add("hits", 0, timeout=None)
    hits = cache.incr("hits")

    with connection.cursor() as cursor:
        cursor.execute("SELECT version()")
        db_version = cursor.fetchone()[0]

    return HttpResponse(PAGE.format(server=socket.gethostname(), hits=hits, db_version=db_version))


def health(request):
    return HttpResponse("ok")
