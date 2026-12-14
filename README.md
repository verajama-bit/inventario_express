# Inventario Express

Aplicación web simulada de inventario (Flask) para práctica de CI/CD con Jenkins, Docker y herramientas gratuitas.

## Endpoints
- `GET /` página principal
- `GET /health` → `{"status": "ok", "message": "Sistema de inventario activo"}`
- `GET /products` → lista de productos

## Ejecutar en local (VS Code)
```bash
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
python -m src.app            # http://localhost:5000/health
python -m pytest -v          # pruebas
```

## Docker
```bash
docker build -t inventario-express .
docker run -p 5000:5000 inventario-express
```

## Pipeline
`Jenkinsfile` define 6 etapas: validación, dependencias, pruebas, construcción, imagen Docker y despliegue simulado.
