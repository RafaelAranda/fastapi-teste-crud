# FastAPI CRUD (sem banco de dados)

Exemplo de estrutura em camadas com GET, POST, PUT e DELETE.

## Rodar
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Docs interativas: http://127.0.0.1:8000/docs

## Testes
```bash
pytest
```

## Endpoints
| Verbo  | Rota               | Sucesso | Erros    |
|--------|--------------------|---------|----------|
| GET    | /api/v1/items      | 200     | 422      |
| GET    | /api/v1/items/{id} | 200     | 404, 422 |
| POST   | /api/v1/items      | 201     | 422      |
| PUT    | /api/v1/items/{id} | 200     | 404, 422 |
| DELETE | /api/v1/items/{id} | 204     | 404      |

## Camadas
- `api/`: rotas, status HTTP, injeção de dependências
- `schemas/`: contratos de entrada/saída (Pydantic)
- `services/`: regras de negócio
- `repositories/`: acesso a dados (aqui, em memória)
- `core/`: configuração e exceções
