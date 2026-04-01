docker run -p 8000:80 --env-file .env gestion-usuarios
docker build -t gestion-usuarios .    
docker compose up
docker compose down -v para q se borre lo viejo