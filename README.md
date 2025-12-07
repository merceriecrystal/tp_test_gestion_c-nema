# TP Test Gestion Cinéma

Ce projet contient 4 microservices simples en Flask pour gérer un cinéma:

- `les filme` : gestion des films (movies) — port 5000
- `sale` : gestion des salles (halls) — port 5001
- `science` : gestion des séances / sessions (sessions) — port 5002
- `reservation` : gestion des réservations — port 5003

Chaque microservice expose des endpoints REST simples et utilise une base SQLite locale.

Démarrage (avec Docker Compose) :

```powershell
cd "c:\Users\Win\Desktop\Ing_4eme\web\tp_test\tp_test_gestion_cénema"
docker-compose up --build
```

Endpoints principaux (exemples):

- GET `/movies` (les filme)
- POST `/movies` {title,director,year}
- GET `/halls` (sale)
- POST `/halls` {name,capacity}
- GET `/sessions` (science)
- POST `/sessions` {movie_id,hall_id,start_time,price}
- GET `/reservations` (reservation)
- POST `/reserve` {session_id,seat,customer}

Notes:
- Les dossiers `les filme`, `sale`, `science`, `reservation` contiennent un `Dockerfile` et un `requirements.txt`.
- Les bases SQLite sont créées automatiquement au premier lancement du service.
