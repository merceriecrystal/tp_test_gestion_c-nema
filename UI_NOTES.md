UI pages for microservices

Each microservice exposes a small web UI at the `/ui` path (development convenience):

- les filme: http://localhost:5000/ui — list and add movies
- sale: http://localhost:5001/ui — list and add halls
- science: http://localhost:5002/ui — list and add sessions
- reservation: http://localhost:5003/ui — list and create reservations

Gateway home: http://localhost:8000

If you want a single centralized UI that talks to the gateway, I can add it next.