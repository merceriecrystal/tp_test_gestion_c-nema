Gateway - Usage

La gateway fournie une page d'accueil et un proxy simple vers les microservices.

Accès:
- Page d'accueil (liste des services): http://localhost:8000/
- Proxy endpoint: http://localhost:8000/api/<service>/<path>

Services mappés:
- movies -> http://les_filme:5000 (exposé localement sur http://localhost:5000)
- sale -> http://sale_service:5001 (http://localhost:5001)
- science -> http://science_service:5002 (http://localhost:5002)
- reservation -> http://reservation_service:5003 (http://localhost:5003)

Exemples (depuis l'hôte):

GET la liste des films via le gateway:

```
curl http://localhost:8000/api/movies/movies
```

Créer une réservation via le gateway:

```
curl -X POST http://localhost:8000/api/reservation/reserve -H "Content-Type: application/json" -d '{"session_id":1,"seat":"A1","customer":"Alice"}'
```

Notes:
- Le proxy transmet le corps JSON et retourne la réponse brute du microservice.
- Pour la production, ajouter des validations, timeout, et authentification.
