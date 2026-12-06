# Payment API — Real-Time Notifications

API de pagamentos simulados via PIX, desenvolvida com Flask e PostgreSQL, com foco na implementação de notificações em tempo real utilizando WebSockets.

O projeto tem como objetivo demonstrar como aplicações backend podem processar pagamentos, armazenar informações e notificar clientes automaticamente sobre alterações no status de uma transação, sem a necessidade de atualizar manualmente a página.

## Sobre o projeto

A aplicação simula o fluxo de pagamento de um e-commerce, permitindo criar pagamentos PIX, gerar informações associadas à transação e receber confirmações de pagamento através de uma API.

Após a confirmação, o backend será responsável por atualizar o status da transação no banco de dados e enviar uma notificação em tempo real ao frontend conectado.

## Tecnologias utilizadas

### Backend
- Python
- Flask
- Flask-Smorest
- Marshmallow
- Flask-SQLAlchemy
- Flask-Migrate
- SQLAlchemy
- PostgreSQL

### Infraestrutura
- Docker
- Docker Compose
- PostgreSQL

### Comunicação em tempo real
- WebSockets

### Documentação
- Swagger UI
- OpenAPI 3.0.3

## Funcionalidades

- [x] Estrutura inicial da API com Flask.
- [x] Configuração do PostgreSQL.
- [x] Containerização do banco de dados com Docker.
- [x] Modelagem da entidade Payment.
- [x] Gerenciamento de migrations com Flask-Migrate.
- [x] Documentação dos endpoints com Swagger.
- [x] Criação de pagamentos PIX.
- [ ] Geração dinâmica de QR Codes.
- [ ] Consulta de informações de pagamentos.
- [ ] Confirmação simulada de pagamentos.
- [ ] Atualização do status da transação.
- [ ] Implementação de comunicação via WebSockets.
- [ ] Notificações automáticas ao frontend.
- [ ] Desenvolvimento de uma interface para simulação do fluxo de pagamento.

## Arquitetura

A aplicação utiliza uma organização modular, separando as responsabilidades de acesso aos dados, modelos, rotas e regras de negócio.

```text
flask-realtime-api/
│
├── db_models/
│   └── payment.py
│
├── repository/
│   └── database.py
│
├── routes/
│   └── payment.py
│
├── services/
│
├── schemas/
│
├── migrations/
│
├── .env.example
├── .gitignore
├── app.py
├── docker-compose.yml
└── requirements.txt
```

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/payments/pix` | Cria um pagamento PIX |
| POST | `/payments/pix/confirmation` | Recebe uma confirmação simulada |
| GET | `/payments/pix/{payment_id}` | Consulta um pagamento |

## Executando o projeto

### 1. Clone o repositório

```bash
git clone <repository-url>
cd flask-realtime-api
```

### 2. Crie o ambiente virtual

```bash
python3 -m venv .venv
```

Ative o ambiente:

```bash
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
DATABASE_URL=postgresql+psycopg://payment_user:payment_password@localhost:5432/payment_db
SECRET_KEY=your-secret-key
```

### 5. Inicie o PostgreSQL

```bash
docker compose up -d
```

### 6. Execute as migrations

```bash
flask --app app db upgrade
```

### 7. Inicie a aplicação

```bash
flask --app app run --debug
```

A API estará disponível em:

```text
http://127.0.0.1:5000
```

## Documentação da API

A documentação interativa é disponibilizada através do Swagger UI.

```text
http://127.0.0.1:5000/swagger-ui
```