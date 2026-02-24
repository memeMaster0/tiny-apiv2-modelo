# Template de Requisição à API v2 do Tiny

Modelo de scripts em Python para consumir a API Tiny, com dois modos:

- **Modo genérico (qualquer endpoint)** -> `tiny_generic.py`
- **Modo vendas (pedido.pesquisa)** -> `vendas_template.py`

No geral, a ideia é:

- **parâmetros em `.env`** (tokens, pastas de saída, endpoint)
- **datas padrão** (Mês Atual + Mês Anterior) ou datas manuais

Ideal para publicar no GitHub e permitir que outras pessoas só precisem ajustar parâmetros, sem reescrever a lógica.

---

## Pré-requisitos

- Python 3.10+ instalado
- Git instalado (opcional, para clonar o repositório)

---

## Instalação

```bash
git clone https://github.com/SEU_USUARIO/tiny-apiv2-modelo.git
cd tiny-apiv2-modelo

python -m venv .venv
.venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

## Configuração (`.env`)

### Modo 1 – Genérico (recomendado, 1 token, qualquer endpoint)

1. Copie o arquivo de exemplo genérico:

```bash
copy .env.generic.example .env
```

2. Edite o arquivo `.env` e preencha:

- `TINY_TOKEN`: seu token da Tiny
- `TINY_ENDPOINT_URL`: URL completa do endpoint que quer chamar  
  (ex.: `https://api.tiny.com.br/api2/pedidos.pesquisa.php`)
- `OUTPUT_DIR`: pasta onde o JSON será salvo
- Variáveis `PARAM_...` que viram parâmetros na URL  
  (ex.: `PARAM_formato=json`, `PARAM_dataInicial=01/01/2025`)

3. Para usar, basta rodar:

```bash
python tiny_generic.py
```

---

### Modo 2 – Vendas (script mais completo, baseado em pedidos.pesquisa)

1. Copie o arquivo de exemplo de vendas:

```bash
copy .env.example .env
```

2. Edite o arquivo `.env` e preencha:

- **TINY_PEDIDOS_PESQUISA_URL** (normalmente já vem preenchido)
- **TINY_TOKEN_1**, **TINY_TOKEN_2** (se usar 2 lojas)
- **DESTINO_TOKEN1**, **DESTINO_TOKEN2**: pastas onde os Excel serão salvos
- **DESTINO_VENDAS_PRESENCIAIS**: pasta para vendas presenciais (Execução 2)

3. (Opcional) Se quiser definir **datas manuais**, preencha:

- `DATA_INICIAL_MANUAL`
- `DATA_FINAL_MANUAL`

Se esses campos ficarem vazios, o script utiliza automaticamente:

- **Execução 1:** Mês Atual + Mês Anterior
- **Execução 2:** Mês Atual + Mês Anterior (somente pedidos com marcador "Venda Presencial")

---

## Como executar

Ative o ambiente virtual (se ainda não estiver ativo) e rode o modo que preferir:

- **Modo genérico (mais simples, qualquer endpoint)**

```bash
python tiny_generic.py
```

- **Modo vendas (relatórios em Excel, 2 execuções)**

```bash
python vendas_template.py
```

O script irá:

1. Ler as variáveis do `.env`
2. Buscar pedidos na API Tiny para:
   - **Execução 1:** Vendas normais (sem marcador)
   - **Execução 2:** Vendas presenciais (marcador "Venda Presencial")
3. Gerar arquivos `.xlsx` nas pastas configuradas no `.env`

---

## Estrutura dos arquivos gerados

Os arquivos Excel são criados **separados por loja e período**, seguindo a mesma ideia do script original:

- Para **vendas normais**:
  - Usa os nomes configurados internamente no script (baseados nas datas calculadas)
- Para **vendas presenciais**:
  - Usa nomes no formato `AmbroJR MM.AAAA`, `UseAmbro MM.AAAA` (ou similares), conforme o nome da loja

As colunas exportadas são apenas as mais relevantes dos pedidos (id, número, data, valor, vendedor, situação, rastreamento, etc.).

---

## Adaptações rápidas

Quem for usar este modelo normalmente só precisa:

- **Editar o `.env`** com:
  - Tokens da Tiny
  - Pastas de destino
  - (Opcional) Datas manuais
- **Opcionalmente ajustar** dentro do `vendas_template.py`:
  - Lista de colunas a exportar
  - Intervalos de datas padrão
  - Marcador usado para vendas presenciais

---

## Aviso importante

- **NUNCA** comite o arquivo `.env` com tokens reais.
- O repositório já contém:
  - `.gitignore` ignorando `.env` e ambientes virtuais
  - `.env.example` apenas com chaves de exemplo

