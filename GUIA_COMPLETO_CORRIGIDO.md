# Guia Completo - Site Platô Fit Meal Prep (CORRIGIDO)

## 🚀 Seu Site Está Pronto e Otimizado!

Parabéns! Seu site completo de vendas de marmitas foi corrigido e otimizado para um funcionamento suave. Abaixo, detalho as correções realizadas e um guia passo a passo para você rodar, testar e publicar seu projeto.

### ✅ Correções Realizadas:

1.  **Estrutura de Importação do Backend (Flask)**:
    *   **Problema**: O projeto Flask estava com problemas de importação circular e caminhos relativos incorretos, especialmente após a introdução de `sys.path.insert`. Isso causava falhas na inicialização do servidor e na criação do banco de dados.
    *   **Solução**: Centralizei a inicialização do `SQLAlchemy` em um novo arquivo `database.py` dentro da pasta `src` do backend. Todos os modelos (`user.py`, `marmita.py`) e o `main.py` agora importam a instância `db` deste arquivo central. Além disso, ajustei as importações nos `routes` para serem consistentes com a nova estrutura, removendo a necessidade de `sys.path.insert` complexos e garantindo que o `db.create_all()` fosse executado corretamente no contexto da aplicação Flask.

2.  **Inicialização do Banco de Dados**: 
    *   **Problema**: Devido aos problemas de importação, o banco de dados `app.db` não estava sendo criado ou populado corretamente, resultando em endpoints de API vazios ou com erros.
    *   **Solução**: Após corrigir a estrutura de importação e inicialização do `db`, garanti que o `db.create_all()` fosse chamado dentro do `app.app_context()` em `main.py`. Também incluí a remoção do arquivo `app.db` antes de cada inicialização para garantir um estado limpo para testes.

3.  **Configuração do Frontend (Vite)**:
    *   **Problema**: O frontend React, construído com Vite, não estava carregando corretamente os assets (CSS e JS) quando servido pelo Flask, resultando em uma página em branco. Isso ocorria porque o Vite não estava configurado para gerar caminhos de assets relativos à raiz do servidor.
    *   **Solução**: Adicionei a propriedade `base: '/'` ao `vite.config.js`. Isso garante que os caminhos dos assets gerados pelo build do Vite sejam absolutos em relação à raiz do servidor, permitindo que o Flask os sirva corretamente.

## 🔧 Como Rodar o Site no VSCode

Para rodar o projeto no seu ambiente local usando o VSCode, siga os passos abaixo:

### Pré-requisitos:

*   **Python 3.x**: Certifique-se de ter o Python instalado. Recomenda-se usar um ambiente virtual.
*   **Node.js e pnpm**: O frontend utiliza Node.js e pnpm para gerenciamento de pacotes. Instale-os se ainda não tiver.
*   **VSCode**: Com as extensões recomendadas para Python e JavaScript/React.

### Passos:

1.  **Abra o Projeto no VSCode**:
    *   Descompacte o arquivo `platofitsite_otimizado.zip` em uma pasta de sua escolha.
    *   Abra essa pasta no VSCode (`File > Open Folder...`).

2.  **Configurar o Backend (Flask)**:
    *   Abra o terminal integrado do VSCode (`Terminal > New Terminal`).
    *   Navegue até a pasta do backend:
        ```bash
        cd platofitsite/backend
        ```
    *   Crie e ative um ambiente virtual (recomendado):
        ```bash
        python3 -m venv venv
        source venv/bin/activate  # No Linux/macOS
        # venv\Scripts\activate   # No Windows PowerShell
        ```
    *   Instale as dependências do Python:
        ```bash
        pip install -r requirements.txt
        ```
    *   Navegue para a pasta `src` e inicie o servidor Flask. Para um ambiente de desenvolvimento, você pode rodar em modo debug:
        ```bash
        cd src
        python3 main.py
        ```
        O servidor deve iniciar na porta `5000` (ex: `http://127.0.0.1:5000`). Mantenha este terminal aberto, pois o servidor estará rodando nele.

3.  **Configurar o Frontend (React com Vite)**:
    *   Abra um **novo** terminal integrado no VSCode.
    *   Navegue até a pasta do frontend:
        ```bash
        cd platofitsite/frontend
        ```
    *   Instale as dependências do Node.js com pnpm:
        ```bash
        pnpm install
        ```
    *   Construa o projeto para produção. Isso criará uma pasta `dist` com os arquivos estáticos otimizados:
        ```bash
        pnpm run build
        ```
    *   Copie os arquivos gerados para a pasta `static` do backend. **Importante**: O backend serve os arquivos estáticos do frontend. Certifique-se de que a pasta `dist` do frontend seja copiada para `backend/src/static`.
        ```bash
        cp -r dist/* ../backend/src/static/
        ```
        *Se você precisar fazer alterações no frontend, precisará rodar `pnpm run build` e copiar os arquivos novamente.* 

4.  **Acessar o Site**:
    *   Com o servidor Flask rodando, abra seu navegador e acesse: `http://127.0.0.1:5000`.

## 🧪 Como Testar a API

Você pode testar a API usando ferramentas como `curl` (via terminal) ou clientes HTTP como Postman/Insomnia.

### 1. Popular o Banco de Dados (opcional, mas recomendado para testes iniciais)

Para ter dados de exemplo no banco, você pode chamar o endpoint de `seed`:

```bash
curl -X POST http://localhost:5000/api/seed
```

Você deve receber uma resposta como:
```json
{
  "message": "Banco de dados populado com 8 marmitas de exemplo",
  "success": true
}
```
*Se você rodar este comando mais de uma vez, ele informará que o banco já está populado.*

### 2. Obter Marmitas

```bash
curl http://localhost:5000/api/marmitas
```

Resposta esperada (lista de marmitas):
```json
{
  "data": [
    {
      "categoria": "Proteína Animal",
      "created_at": "...",
      "descricao": "...",
      "disponivel": true,
      "id": 1,
      "imagem_url": "/static/images/frango-batata-doce.jpg",
      "nome": "Frango Grelhado com Batata Doce",
      "preco": 18.9
    },
    // ... outras marmitas
  ],
  "success": true
}
```

### 3. Criar um Pedido (com teste de WhatsApp)

Para testar a integração com o WhatsApp, você pode fazer um `POST` para o endpoint de pedidos. O retorno incluirá a URL do WhatsApp.

```bash
curl -X POST -H "Content-Type: application/json" -d '{
    "nome_cliente": "Seu Nome",
    "telefone": "5511999999999",
    "endereco": "Seu Endereço, 123",
    "marmita_id": 1, 
    "quantidade": 2,
    "observacoes": "Sem cebola, por favor."
}' http://localhost:5000/api/pedidos
```

Resposta esperada:
```json
{
  "data": {
    "created_at": "...",
    "endereco": "Seu Endereço, 123",
    "id": 1,
    "marmita": {
      "categoria": "Proteína Animal",
      "created_at": "...",
      "descricao": "...",
      "disponivel": true,
      "id": 1,
      "imagem_url": "/static/images/frango-batata-doce.jpg",
      "nome": "Frango Grelhado com Batata Doce",
      "preco": 18.9
    },
    "marmita_id": 1,
    "nome_cliente": "Seu Nome",
    "observacoes": "Sem cebola, por favor.",
    "quantidade": 2,
    "status": "pendente",
    "telefone": "5511999999999"
  },
  "message": "Pedido realizado com sucesso!",
  "success": true,
  "whatsapp_url": "https://wa.me/5511940619777?text=..."
}
```

Você pode copiar a `whatsapp_url` e colá-la no navegador para simular o envio da mensagem. **Bloqueadores de popup não afetam a API diretamente**, pois ela apenas retorna a URL. O redirecionamento para o WhatsApp ocorre no frontend. Se o navegador bloquear o popup, o usuário precisará clicar manualmente no link.

## 🚀 Como Publicar o Site

Publicar um site Flask/React envolve algumas etapas, dependendo do provedor de hospedagem. Abaixo, apresento um guia geral para as opções mais comuns:

### Opções de Hospedagem:

1.  **Servidor Virtual Privado (VPS) / Cloud (Ex: AWS EC2, DigitalOcean, Google Cloud)**:
    *   **Backend**: Você precisará de um servidor WSGI (como Gunicorn ou uWSGI) para rodar a aplicação Flask em produção, e um servidor web (como Nginx ou Apache) para atuar como proxy reverso e servir os arquivos estáticos.
        1.  **Instale Dependências**: `sudo apt update && sudo apt install python3-pip python3-venv nginx gunicorn`
        2.  **Clone o Projeto**: `git clone <seu_repositorio> platofitsite`
        3.  **Configure o Ambiente Virtual**: `cd platofitsite/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
        4.  **Configure Gunicorn**: Crie um arquivo `gunicorn_config.py` ou use a linha de comando para rodar Gunicorn apontando para `main:app` dentro de `backend/src`.
        5.  **Configure Nginx**: Crie um arquivo de configuração Nginx para seu domínio, apontando para o Gunicorn e servindo os arquivos estáticos da pasta `backend/src/static`.
        6.  **Gerencie com Systemd**: Crie um serviço systemd para o Gunicorn para garantir que ele inicie automaticamente e reinicie em caso de falha.

2.  **Plataformas PaaS (Platform as a Service) (Ex: Heroku, Render, Google App Engine)**:
    *   Estas plataformas simplificam muito o deploy. Você geralmente só precisa configurar um `Procfile` (para Heroku/Render) ou `app.yaml` (para GAE) que diga à plataforma como iniciar seu servidor Flask.
    *   **Exemplo de `Procfile` para Heroku/Render (na raiz do projeto `platofitsite`):**
        ```
        web: gunicorn backend.src.main:app
        ```
    *   Você precisará garantir que o `requirements.txt` esteja na raiz do diretório `backend` e que o `build` do frontend seja feito e copiado para `backend/src/static` antes do deploy.

3.  **Hospedagem de Sites Estáticos (para o Frontend) + API Separada (para o Backend)**:
    *   Se você quiser separar o frontend do backend, pode hospedar o frontend (a pasta `dist` gerada pelo Vite) em serviços como Netlify, Vercel, GitHub Pages ou Firebase Hosting.
    *   O backend (API Flask) precisaria ser hospedado separadamente em um VPS, PaaS ou serviço de Function as a Service (FaaS) como AWS Lambda, Google Cloud Functions, etc.
    *   Nesse caso, você precisaria ajustar a URL base da API no seu código frontend para apontar para o domínio onde sua API Flask está hospedada.

### Passos de Deploy (Geral):

1.  **Prepare o Backend para Produção**:
    *   Remova `debug=True` de `app.run()` em `main.py`.
    *   Considere usar variáveis de ambiente para `SECRET_KEY` e `SQLALCHEMY_DATABASE_URI`.

2.  **Prepare o Frontend para Produção**:
    *   Certifique-se de que `pnpm run build` foi executado e os arquivos da pasta `dist` foram copiados para `backend/src/static`.

3.  **Controle de Versão (Git)**:
    *   Inicialize um repositório Git no seu projeto e faça commits regulares.
    *   Crie um arquivo `.gitignore` para excluir `node_modules`, `venv`, `dist`, `__pycache__`, `*.pyc`, `app.db`, `server.log` e outros arquivos temporários.

4.  **Escolha seu Provedor de Hospedagem**:
    *   Siga a documentação específica do provedor escolhido para configurar o deploy. A maioria dos provedores PaaS tem integração direta com Git, facilitando o deploy automático a cada push.

Com estas correções e o guia detalhado, você deve ser capaz de rodar, testar e publicar seu site Platô Fit Meal Prep com sucesso. Se tiver mais alguma dúvida, estou à disposição!

