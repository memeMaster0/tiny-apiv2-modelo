import os
from pathlib import Path

import requests
from dotenv import load_dotenv


def carregar_env():
    """Carrega variáveis do .env (se existir)."""
    load_dotenv()

    token = os.getenv("TINY_TOKEN", "").strip()
    endpoint = os.getenv("TINY_ENDPOINT_URL", "").strip()
    output_dir = os.getenv("OUTPUT_DIR", "").strip()

    if not token:
        print("❌ ERRO: Defina TINY_TOKEN no arquivo .env")
        return None, None, None

    if not endpoint:
        print("❌ ERRO: Defina TINY_ENDPOINT_URL no arquivo .env")
        return None, None, None

    if not output_dir:
        print("❌ ERRO: Defina OUTPUT_DIR no arquivo .env")
        return None, None, None

    return token, endpoint, output_dir


def montar_parametros(token: str) -> dict:
    """
    Monta os parâmetros da requisição.

    - Sempre envia o token.
    - Qualquer variável de ambiente que comece com PARAM_ vira parâmetro.
      Ex.: PARAM_formato=json  ->  formato=json
    """
    params = {"token": token}

    for chave, valor in os.environ.items():
        if not chave.startswith("PARAM_"):
            continue
        nome_param = chave.replace("PARAM_", "", 1)
        if valor.strip():
            params[nome_param] = valor.strip()

    return params


def chamar_endpoint(endpoint: str, params: dict) -> dict:
    """Faz a requisição GET simples ao endpoint informado."""
    print("🔗 Chamando endpoint Tiny...")
    print(f"URL: {endpoint}")
    print(f"Parâmetros: {params}")

    resp = requests.get(endpoint, params=params, timeout=60)
    print(f"➡️ Status HTTP: {resp.status_code}")

    resp.raise_for_status()
    return resp.json()


def salvar_json(dados: dict, output_dir: str) -> Path:
    """Salva o JSON retornado em um arquivo na pasta de saída."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    arquivo = Path(output_dir) / "resultado_tiny.json"
    arquivo.write_text(
        __import__("json").dumps(dados, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return arquivo


def main():
    print("=" * 70)
    print("🚀 tiny_generic.py - Modelo simples para chamar QUALQUER endpoint da Tiny")
    print("=" * 70)

    token, endpoint, output_dir = carregar_env()
    if not all([token, endpoint, output_dir]):
        return

    params = montar_parametros(token)

    try:
        dados = chamar_endpoint(endpoint, params)
    except Exception as e:
        print(f"❌ Erro ao chamar a API Tiny: {e}")
        return

    arquivo = salvar_json(dados, output_dir)
    print(f"✅ Resposta salva em: {arquivo}")
    print("✅ Pronto! Agora você pode abrir o JSON e adaptar conforme precisar.")


if __name__ == "__main__":
    main()

