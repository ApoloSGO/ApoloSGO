# VersionTrack API (Django)

API REST para um sistema de **controle de versões** inspirado no design enviado do Figma (VersionTrack).

## Stack
- Django
- Django REST Framework
- SQLite (default)

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Base URL local: `http://127.0.0.1:8000/api/`

---

## Recursos implementados

### 1) Projetos
- `GET /api/projects/`
- `POST /api/projects/`
- `GET /api/projects/{id}/`
- `PUT/PATCH /api/projects/{id}/`
- `DELETE /api/projects/{id}/`
- `GET /api/projects/{id}/timeline/` → timeline de versões do projeto

Campos principais:
- `name`
- `description`
- `repository_url`
- `status`

### 2) Versões
- `GET /api/versions/`
- `POST /api/versions/`
- `GET /api/versions/{id}/`
- `PUT/PATCH /api/versions/{id}/`
- `DELETE /api/versions/{id}/`

Filtros por query params:
- `project=<id>`
- `stage=draft|review|released`

Campos principais:
- `project`
- `number` (ex.: `1.0.0`)
- `title`
- `summary`
- `stage`
- `release_date`

### 3) Itens de mudança (changelog)
- `GET /api/changes/`
- `POST /api/changes/`
- `GET /api/changes/{id}/`
- `PUT/PATCH /api/changes/{id}/`
- `DELETE /api/changes/{id}/`

Filtros por query params:
- `version=<id>`
- `type=feature|fix|docs|refactor`

Campos principais:
- `version`
- `type`
- `description`
- `author`

---

## Arquitetura rápida
- `api/models.py`: entidades de domínio (`Project`, `Version`, `ChangeItem`)
- `api/serializers.py`: serialização e validação
- `api/views.py`: viewsets e filtros de listagem
- `api/urls.py`: rotas REST via `DefaultRouter`

## Próximos passos sugeridos
- Autenticação JWT
- Permissões por papel (owner, maintainer, viewer)
- Upload de anexos por versão
- Webhooks para integração com GitHub/GitLab
