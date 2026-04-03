# ProjetoFinanceiro

Sistema de importacao de despesas financeiras com frontend em HTML/CSS/JavaScript, backend em Flask e armazenamento em Google Sheets.

## Estrutura

- `frontend`: tela para selecionar e enviar o arquivo Excel.
- `backend`: API Flask para processar o Excel e gravar no Google Sheets.

## Requisitos do Excel

O arquivo deve conter exatamente as colunas:

- `Data`
- `Descrição`
- `Valor`

Cada linha do Excel vira uma nova linha no Google Sheets com o formato:

- `ID`
- `Data`
- `Descrição`
- `Valor`
- `Categoria` (vazia)

## Configuracao do backend

1. Copie `backend/.env.example` para `backend/.env`.
2. Preencha:
   - `GOOGLE_SHEETS_ID`
   - `GOOGLE_SHEETS_WORKSHEET`
   - `GOOGLE_SERVICE_ACCOUNT_FILE`
3. Garanta que a conta de servico tenha acesso de edicao na planilha.

## Execucao

### Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend

Abra `frontend/index.html` no navegador.

## Rota principal

- `POST /import/expenses` (multipart/form-data, campo `file`)

#=================================================================
# Como executar o backend

Guia para o projeto **ProjetoFinanceiro** (Flask + Google Sheets + categorização Gemini).

## Pré-requisitos

- Python 3.10 ou superior instalado
- Conta Google Cloud / planilha Google compartilhada com a conta de serviço
- Chave da API Gemini (Google AI Studio), só para a rota de categorização

## 1) Abrir terminal na pasta backend (Command Prompt / cmd)

```cmd
cd d:\zProjeto_Final\ProjetoFinanceiro\backend
```

## 2) Criar ambiente virtual (recomendado)

```cmd
python -m venv .venv
```

## 3) Ativar ambiente virtual

```cmd
.venv\Scripts\activate.bat
```

No cmd não é necessário usar `Set-ExecutionPolicy` (isso é mais comum no PowerShell).

## 4) Instalar dependências

```cmd
pip install -r requirements.txt
```

O SDK atual é o pacote **`google-genai`** (não use mais `google-generativeai`). Se ainda tiver o pacote antigo instalado, pode remover com `pip uninstall google-generativeai`.

## 5) Criar arquivo `.env`

Copie o exemplo:

```cmd
copy .env.example .env
```

Edite o `.env` com os dados reais:

```env
PORT=3333
GOOGLE_SHEETS_ID=SEU_ID_DA_PLANILHA
GOOGLE_SHEETS_WORKSHEET=Despesas
GOOGLE_SERVICE_ACCOUNT_FILE=credentials.json
GEMINI_API_KEY=SUA_CHAVE_GEMINI
GEMINI_MODEL=gemini-2.0-flash
```

| Variável | Uso |
|----------|-----|
| `GOOGLE_SHEETS_ID` | ID da planilha (trecho entre `/d/` e `/edit` na URL) |
| `GOOGLE_SHEETS_WORKSHEET` | Nome da aba onde estão as despesas |
| `GOOGLE_SERVICE_ACCOUNT_FILE` | Caminho do JSON da conta de serviço |
| `GEMINI_API_KEY` | Chave em [Google AI Studio](https://aistudio.google.com/apikey) — necessária só para `POST /categorizar` |
| `GEMINI_MODEL` | Modelo Gemini (padrão `gemini-2.0-flash`; ajuste se a API indicar outro nome) |

A importação de Excel (`POST /import/expenses`) **não** precisa do Gemini; a categorização automática **precisa** de `GEMINI_API_KEY`.

## 6) Credenciais do Google (Sheets)

1. Salve o JSON da conta de serviço como `credentials.json` na pasta `backend` (ou use outro caminho e atualize `GOOGLE_SERVICE_ACCOUNT_FILE` no `.env`).
2. Compartilhe a planilha com o **e-mail da conta de serviço** (tipo `algo@projeto.iam.gserviceaccount.com`) com permissão de **editor**.
3. Na primeira linha da aba, use cabeçalhos compatíveis com o sistema: colunas incluindo **ID**, **Data**, **Descrição**, **Valor**, **Categoria** (a importação grava nessa ordem).

## 7) Iniciar o servidor

```cmd
python app.py
```

O servidor sobe em `http://localhost:3333` (ou na porta definida em `PORT`).

## Rotas principais

| Método | Caminho | Descrição |
|--------|---------|-----------|
| GET | `/teste` | Verifica se o servidor está no ar |
| POST | `/import/expenses` | Envia arquivo Excel (`multipart/form-data`, campo `file`) |
| POST | `/categorizar` | Categoriza linhas com coluna Categoria vazia (corpo JSON opcional) |

### Exemplos rápidos (com servidor rodando)

Teste:

```cmd
curl http://localhost:3333/teste
```

Categorizar (corpo vazio ou `{}`):

```cmd
curl -X POST http://localhost:3333/categorizar -H "Content-Type: application/json" -d "{}"
```

Limitar quantas linhas processar:

```cmd
curl -X POST http://localhost:3333/categorizar -H "Content-Type: application/json" -d "{\"limit\": 10}"
```

## Frontend (opcional)

Na pasta `ProjetoFinanceiro\frontend`, abra `index.html` no navegador (ou use uma extensão de “Live Server”) para importar Excel e acionar a categorização; o JavaScript chama `http://localhost:3333` — o backend precisa estar rodando.
