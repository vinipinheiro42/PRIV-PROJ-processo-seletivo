#!/usr/bin/env python3
"""validar_kit.py — confere se o 02-perfil-cliente.yaml está pronto para uso.

Uso:
    python3 validar_kit.py 02-perfil-cliente.yaml

Verifica:
  1. Nenhum "<PREENCHER>" (ou outro marcador de placeholder) sobrando.
  2. Campos obrigatórios presentes e não vazios.
  3. Pelo menos 1 cargo-alvo, 1 experiência (ou "primeiro_emprego") e 1 formação.
  4. Alerta (não bloqueia) para dados sensíveis que não deveriam estar no arquivo (CPF, RG, cartão).

Funciona com PyYAML (pip install pyyaml). Sem PyYAML, roda em modo simplificado (só itens 1 e 4).
Código de saída: 0 = pronto, 1 = pendências, 2 = erro de leitura.
"""
import re
import sys

PLACEHOLDERS = ["<PREENCHER>", "<preencher>", "PREENCHER", "TODO", "XXX"]

OBRIGATORIOS = [
    "atualizado_em",
    "identificacao.nome_profissional",
    "identificacao.cidade_uf",
    "momento.situacao",
    "momento.horas_semana_busca",
    "area.area_principal",
    "area.anos_experiencia",
    "alvos.cargos_prioridade",
    "alvos.senioridade_alvo",
    "condicoes.modelo_trabalho",
    "condicoes.regime",
    "condicoes.pretensao.minimo_aceitavel",
    "formacao",
    "competencias.tecnicas",
    "competencias.comportamentais",
]

SENSIVEIS = [
    (re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"), "parece um CPF"),
    (re.compile(r"\b\d{2}\.\d{3}\.\d{3}-[\dxX]\b"), "parece um RG"),
    (re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"), "parece um número de cartão"),
    (re.compile(r"(?i)\b(senha|password)\s*[:=]"), "parece conter senha"),
]


def get_path(data, path):
    cur = data
    for key in path.split("."):
        if not isinstance(cur, dict) or key not in cur:
            return None
        cur = cur[key]
    return cur


def vazio(valor):
    if valor is None:
        return True
    if isinstance(valor, str):
        return valor.strip() == ""
    if isinstance(valor, (list, dict)):
        return len(valor) == 0
    return False


def achar_placeholders_texto(texto):
    achados = []
    for n, linha in enumerate(texto.splitlines(), 1):
        conteudo = linha.split("#", 1)[0]  # ignora comentários
        for p in PLACEHOLDERS:
            if p in conteudo:
                achados.append((n, linha.strip()))
                break
    return achados


def achar_sensiveis(texto):
    alertas = []
    for n, linha in enumerate(texto.splitlines(), 1):
        conteudo = linha.split("#", 1)[0]
        for rx, motivo in SENSIVEIS:
            if rx.search(conteudo):
                alertas.append((n, motivo))
    return alertas


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 validar_kit.py 02-perfil-cliente.yaml")
        return 2
    caminho = sys.argv[1]
    try:
        with open(caminho, encoding="utf-8") as fh:
            texto = fh.read()
    except OSError as exc:
        print(f"ERRO: não consegui abrir {caminho}: {exc}")
        return 2

    problemas = []
    for n, linha in achar_placeholders_texto(texto):
        problemas.append(f"linha {n}: placeholder sobrando -> {linha}")

    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None
        print("Aviso: PyYAML não instalado; rodando em modo simplificado (pip install pyyaml para a checagem completa).")

    if yaml is not None:
        try:
            data = yaml.safe_load(texto) or {}
        except yaml.YAMLError as exc:
            print(f"ERRO: YAML inválido: {exc}")
            return 2
        if not isinstance(data, dict):
            print("ERRO: o arquivo não tem o formato esperado (mapa de campos).")
            return 2
        for campo in OBRIGATORIOS:
            if vazio(get_path(data, campo)):
                problemas.append(f"campo obrigatório vazio ou ausente: {campo}")
        situacao = str(get_path(data, "momento.situacao") or "")
        exps = get_path(data, "experiencias")
        if situacao != "primeiro_emprego" and vazio(exps):
            problemas.append("inclua pelo menos 1 experiência (ou use situacao: primeiro_emprego)")
        if isinstance(exps, list):
            for i, exp in enumerate(exps, 1):
                if isinstance(exp, dict) and vazio(exp.get("conquistas")):
                    problemas.append(f"experiência {i}: adicione pelo menos 1 conquista")

    alertas = achar_sensiveis(texto)

    print(f"Arquivo: {caminho}")
    if alertas:
        print("\nALERTAS de dados sensíveis (remova do arquivo):")
        for n, motivo in alertas:
            print(f"  - linha {n}: {motivo}")
    if problemas:
        print(f"\nPENDÊNCIAS ({len(problemas)}):")
        for p in problemas:
            print(f"  - {p}")
        print("\nResultado: PERFIL INCOMPLETO. Corrija os itens acima (ou peça ao seu agente) e rode de novo.")
        return 1
    print("\nResultado: PERFIL PRONTO. Pode seguir para a etapa 2 (alvos).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
