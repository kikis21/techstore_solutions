# TECHSTORE SOLUTIONS

Este é um sistema web completo de mini e-commerce/gerenciamento para uma loja de tecnologia, desenvolvido como projeto para o curso Técnico em Desenvolvimento de Sistemas do SENAI. O sistema foca no controle de vendas, estoque, clientes e usuários, com uma interface moderna e responsiva.

## Funcionalidades

*   **Tela de Login:** Autenticação e cadastro de usuários com validação de senha e sessão autenticada.
*   **Dashboard:** Painel informativo com cards de produtos, clientes, vendas e produtos com estoque baixo, além de gráficos interativos.
*   **Página de Produtos:** Cadastro, edição, exclusão e listagem de produtos, com controle de estoque, preço e categoria.
*   **Página de Clientes:** Cadastro, edição, exclusão e busca de clientes.
*   **Página de Vendas:** Registro de vendas, seleção de cliente e produto, atualização automática de estoque e histórico de vendas.

## Tecnologias Utilizadas

*   **Backend:** Python com Flask
*   **Frontend:** HTML, CSS e JavaScript (com Bootstrap 5 e Chart.js)
*   **Banco de Dados:** SQLite (pode ser facilmente adaptado para MySQL)
*   **ORM:** SQLAlchemy
*   **Versionamento:** Git/GitHub

## Estrutura do Projeto

O projeto está organizado nas seguintes pastas:

```
techstore_solutions/
├── templates/              # Arquivos HTML (páginas e componentes)
│   ├── clientes/
│   ├── produtos/
│   ├── vendas/
│   ├── base.html
│   ├── cadastro.html
│   ├── dashboard.html
│   └── login.html
├── static/                 # Arquivos estáticos (CSS, JS, imagens)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── img/
├── routes/                 # Definição das rotas da aplicação
│   ├── auth.py
│   ├── clientes.py
│   ├── main.py
│   ├── produtos.py
│   └── vendas.py
├── models/                 # Definição dos modelos de dados (SQLAlchemy)
│   └── models.py
├── database/               # Pasta para o arquivo do banco de dados SQLite
├── app.py                  # Arquivo principal da aplicação Flask
└── requirements.txt        # Dependências do projeto Python
```

## Como Rodar o Projeto Localmente

Siga os passos abaixo para configurar e executar o projeto em sua máquina local:

### 1. Pré-requisitos

Certifique-se de ter o Python 3 instalado em seu sistema.

### 2. Clone o Repositório

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd techstore_solutions
```

### 3. Crie e Ative um Ambiente Virtual

É uma boa prática usar ambientes virtuais para gerenciar as dependências do projeto.

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: .\venv\Scripts\activate
```

### 4. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 5. Inicialize o Banco de Dados

O banco de dados SQLite será criado automaticamente na primeira execução. Certifique-se de que a pasta `database` exista:

```bash
mkdir -p database
```

### 6. Execute a Aplicação Flask

```bash
python app.py
```

O servidor Flask será iniciado e você poderá acessar a aplicação em `http://127.0.0.1:5000/` (ou a porta indicada no terminal).

## Conectando ao Banco de Dados (SQLite)

O projeto utiliza SQLite por padrão, o que significa que o banco de dados é um arquivo local (`techstore.db`) dentro da pasta `database`. Não é necessário um servidor de banco de dados separado.

*   **Localização:** `techstore_solutions/database/techstore.db`
*   **Gerenciamento:** Você pode usar ferramentas como o DB Browser for SQLite para visualizar e gerenciar o conteúdo do banco de dados.

### Para Usar MySQL (Opcional)

Se desejar usar MySQL, você precisará:

1.  Instalar o driver MySQL para Python:
    ```bash
    pip install PyMySQL
    ```
2.  Atualizar a configuração `SQLALCHEMY_DATABASE_URI` em `app.py` para apontar para o seu servidor MySQL. Exemplo:
    ```python
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://user:password@host/db_name"
    ```
3.  Garantir que seu servidor MySQL esteja em execução e que as credenciais estejam corretas.

## Deploy no Render

O Render é uma plataforma de nuvem que facilita o deploy de aplicações web. Siga estes passos para fazer o deploy do seu projeto Flask:

### 1. Crie uma Conta no Render

Se você ainda não tem uma conta, crie uma em [render.com](https://render.com/).

### 2. Conecte seu Repositório GitHub

No dashboard do Render, clique em "New" -> "Web Service" e conecte seu repositório GitHub onde o projeto `techstore_solutions` está hospedado.

### 3. Configurações do Web Service

Configure seu Web Service com as seguintes opções:

*   **Name:** `techstore-solutions` (ou outro nome de sua preferência)
*   **Region:** Escolha a região mais próxima de você.
*   **Branch:** `main` (ou a branch que contém seu código)
*   **Root Directory:** `techstore_solutions` (o nome da pasta raiz do seu projeto)
*   **Runtime:** `Python 3`
*   **Build Command:** `pip install -r requirements.txt`
*   **Start Command:** `gunicorn app:app` (Você precisará adicionar `gunicorn` ao seu `requirements.txt`)

    *   **Nota:** Para o `Start Command`, `app:app` refere-se ao arquivo `app.py` e à instância `app` do Flask dentro dele. Se você renomeou seu arquivo principal ou a variável da aplicação, ajuste conforme necessário.

### 4. Adicione Gunicorn ao `requirements.txt`

Para que o Render possa executar sua aplicação, você precisará de um servidor WSGI como o Gunicorn. Adicione-o ao seu `requirements.txt`:

```
Flask==2.3.2
Flask-SQLAlchemy==3.0.3
Flask-Login==0.6.2
Werkzeug==2.3.7
SQLAlchemy==2.0.20
gunicorn==20.1.0  # Adicione esta linha
```

### 5. Variáveis de Ambiente (Opcional, mas Recomendado)

Para maior segurança, você pode definir `SECRET_KEY` como uma variável de ambiente no Render em vez de deixá-la no código. No Render, vá para "Environment" e adicione:

*   **Key:** `SECRET_KEY`
*   **Value:** `sua_chave_secreta_aqui` (gere uma chave forte)

E em `app.py`, altere para:

```python
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "techstore_secret_key_123")
```

### 6. Deploy

Clique em "Create Web Service". O Render irá clonar seu repositório, instalar as dependências e iniciar sua aplicação. Você poderá acompanhar o log do deploy e, uma vez concluído, sua aplicação estará acessível na URL fornecida pelo Render.

## Comentários no Código

O código-fonte está amplamente comentado para facilitar a compreensão de cada parte, desde a configuração do Flask e dos modelos de dados até a lógica das rotas e templates. O objetivo é que seja didático e fácil de explicar.

---

**Autor:** Manus AI
**Data:** 27 de maio de 2026
