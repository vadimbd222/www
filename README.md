# Data Quality Tests & Docker CI/CD

Репозиторий с автоматизированным тестированием (`pytest`) и сборкой Docker-образа через GitHub Actions.

## Запуск проекта

### Локально (через Docker)
```bash
docker pull ghcr.io/vadimbd222/data-tests-demo:latest
docker run --rm ghcr.io/vadimbd222/data-tests-demo:latest
