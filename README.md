# DevSecOps Fintech Demo

Pipeline CI/CD con seguridad integrada (DevSecOps) usando **GitHub Actions**, **Bandit** (SAST),
**pip-audit** (SCA) y **Trivy** (escaneo de imagen y filesystem).

## Estructura
```
.
├── .github/workflows/devsecops.yml
├── scripts/quality_gate.py
├── src/app.py
├── src/util.py
├── tests/test_app.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
└── .gitignore
```

## Ejecutar local
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/app.py
# http://127.0.0.1:8000/  y  /health
```

## Seguridad local
```bash
bandit -r src
pip-audit -r requirements.txt
trivy fs .
```

## Tests
```bash
pip install -r requirements-dev.txt
pytest -q
```

## Docker
```bash
docker build -t app-sec:local .
docker run -p 8000:8000 app-sec:local
```

## GitHub Actions
Al hacer push a `main` o `develop`, se ejecutarán: tests, SAST, SCA, build de imagen y escaneos con Trivy, además del **quality gate**.
Los reportes quedan en `Actions > Artifacts`.
