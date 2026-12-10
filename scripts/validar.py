"""Valida todos os códigos de falha do AgroDTC.

Confere:
- se cada arquivo segue o schema (schema/codigo.schema.json);
- se o nome do arquivo bate com o SPN e o FMI de dentro dele;
- se o FMI existe em dados/fmi.yaml;
- se não há dois arquivos para o mesmo SPN + FMI.

Uso: python scripts/validar.py
"""

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

RAIZ = Path(__file__).resolve().parent.parent
PADRAO_NOME = re.compile(r"^spn-(\d+)-fmi-(\d+)\.yaml$")


def main() -> int:
    schema = json.loads((RAIZ / "schema" / "codigo.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validador = Draft202012Validator(schema)

    fmis = yaml.safe_load((RAIZ / "dados" / "fmi.yaml").read_text(encoding="utf-8"))

    erros = []
    vistos = {}
    arquivos = sorted((RAIZ / "dados" / "j1939").glob("*"))

    for arquivo in arquivos:
        nome = arquivo.relative_to(RAIZ).as_posix()

        m = PADRAO_NOME.match(arquivo.name)
        if not m:
            erros.append(f"{nome}: nome fora do padrão spn-<numero>-fmi-<numero>.yaml")
            continue

        try:
            dados = yaml.safe_load(arquivo.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            erros.append(f"{nome}: YAML inválido ({e})")
            continue

        if not isinstance(dados, dict):
            erros.append(f"{nome}: o arquivo precisa conter os campos do código")
            continue

        for erro in validador.iter_errors(dados):
            campo = ".".join(str(p) for p in erro.path) or "(raiz)"
            erros.append(f"{nome}: campo {campo}: {erro.message}")

        spn, fmi = dados.get("spn"), dados.get("fmi")
        if (spn, fmi) != (int(m[1]), int(m[2])):
            erros.append(f"{nome}: o nome do arquivo não bate com spn={spn} e fmi={fmi}")

        if isinstance(fmi, int) and fmi not in fmis:
            erros.append(f"{nome}: FMI {fmi} não existe em dados/fmi.yaml")

        chave = (spn, fmi)
        if chave in vistos:
            erros.append(f"{nome}: SPN {spn} FMI {fmi} já existe em {vistos[chave]}")
        else:
            vistos[chave] = nome

    if erros:
        print(f"Encontrei {len(erros)} problema(s):\n")
        for erro in erros:
            print(f"  - {erro}")
        return 1

    print(f"Tudo certo: {len(arquivos)} código(s) válido(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
