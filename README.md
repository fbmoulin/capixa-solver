# Capixa Solver

API REST para resolver CAPTCHAs usando o serviço NopeCHA.

## Requisitos

- Python 3.12+
- Docker e Docker Compose
- Chave API do NopeCHA ([obtenha aqui](https://nopecha.com))

## Configuração Rápida

1. **Clone o repositório**
```bash
git clone https://github.com/fbmoulin/capixa-solver.git
cd capixa-solver
```

2. **Configure a chave API**
```bash
cp .env.example .env
# Edite .env e adicione sua NOPECHA_API_KEY
```

3. **Suba os serviços com Docker**
```bash
docker-compose up -d --build
```

4. **Teste a API**
```bash
curl http://localhost:8000
```

## Endpoints da API

### GET /
Informações sobre a API e endpoints disponíveis

### GET /health
Health check do serviço (verifica Redis e NopeCHA)

### GET /balance
Consulta o saldo da conta NopeCHA

### POST /solve/hcaptcha
Resolve um hCaptcha

**Request body:**
```json
{
  "sitekey": "b4c45857-0e23-48e6-9017-e28fff99ffb2",
  "url": "https://nopecha.com/demo/hcaptcha#easy"
}
```

**Response:**
```json
{
  "success": true,
  "token": "P1_eyJ0eXAiOiJKV1QiLCJhbGc...",
  "error": null
}
```

## Desenvolvimento Local

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar servidor de desenvolvimento
uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

## Testes de Carga

```bash
locust -f tests/locustfile.py --host=http://localhost:8000
```

## Documentação da API

Acesse http://localhost:8000/docs para a documentação interativa (Swagger UI)

## Estrutura do Projeto

```
capixa-solver/
├── src/
│   ├── __init__.py
│   └── app.py          # FastAPI application
├── tests/
│   └── locustfile.py   # Load testing
├── k8s/
│   └── helm/           # Kubernetes deployment
├── .env.example        # Environment template
├── docker-compose.yml  # Docker orchestration
├── Dockerfile          # Container image
└── requirements.txt    # Python dependencies
```

## Tecnologias

- **FastAPI**: Framework web moderno e rápido
- **NopeCHA**: Serviço de resolução de CAPTCHAs
- **Redis**: Cache e gerenciamento de filas
- **Docker**: Containerização
- **Playwright**: Automação de navegador (imagem base)

## Licença

MIT
