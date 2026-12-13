# Django + Docker Compose

Application Django complète lancée avec **une seule commande** :

- **2 serveurs web** Django (Gunicorn) : `web1` et `web2`
- **Nginx** : reverse proxy et load balancer
- **PostgreSQL** : base de données (données persistées dans un volume)
- **Redis** : cache (compteur de visites)

```text
Navigateur → Nginx (:80) → web1 / web2 → PostgreSQL + Redis
```

## Prérequis

Docker et Docker Compose (v2).

```bash
docker --version
docker compose version
```

## Démarrer

```bash
docker compose up --build
```

Ouvre http://localhost et recharge la page plusieurs fois :

- le badge jaune alterne entre `web1` et `web2` (load balancing Nginx) ;
- le compteur de visites augmente (Redis) ;
- la version de PostgreSQL s'affiche (base de données).

En arrière-plan : `docker compose up -d --build`.

## Commandes utiles

```bash
docker compose ps                  # état des services
docker compose logs -f             # logs de tous les services
docker compose logs -f web1        # logs d'un service
docker compose exec db psql -U appuser -d appdb   # console PostgreSQL
docker compose exec redis redis-cli get :1:hits    # compteur dans Redis
docker compose restart web1        # redémarrer un service
docker compose down                # arrêter et supprimer les conteneurs
docker compose down -v             # idem + supprimer les volumes (perd les données)
```

## Structure

```text
django-compose/
├── docker-compose.yml
├── .env
├── nginx/nginx.conf
└── web/
    ├── Dockerfile
    ├── requirements.txt
    ├── manage.py
    └── config/ (settings.py, urls.py, views.py, wsgi.py)
```

## Points clés du docker-compose.yml

- `x-web: &web` : bloc réutilisé par `web1` et `web2` (pas de répétition).
- `migrate` : tâche unique qui applique les migrations avant le démarrage des serveurs web.
- `healthcheck` + `depends_on: condition` : les services attendent que PostgreSQL et Redis soient prêts.
- Deux réseaux : `frontend` (Nginx ↔ web) et `backend` (web ↔ base, Redis). La base de données n'est jamais exposée.
- Volume `db-data` : les données PostgreSQL survivent à `docker compose down`.
- Un seul port exposé sur l'hôte : le 80 de Nginx.

## Sécurité

`.env` contient des mots de passe de démonstration. Change-les, et ne commite pas ce fichier dans un dépôt public.
