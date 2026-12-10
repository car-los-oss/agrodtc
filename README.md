# AgroDTC

Base aberta de códigos de falha de máquinas agrícolas, com explicação em português, causas prováveis e o que verificar.

*Open database of agricultural machinery fault codes (J1939 SPN/FMI), with plain-language explanations, likely causes and checks. Content is in Brazilian Portuguese; contributions in any language are welcome.*

## Por que existe

Quando o painel do trator mostra `SPN 110 FMI 0`, o operador e o mecânico precisam saber rápido o que aquilo significa e por onde começar. Essa informação costuma ficar espalhada em manuais, fóruns e grupos de WhatsApp. O AgroDTC junta tudo num só lugar, aberto e revisado pela comunidade.

## Como os dados são organizados

```
dados/
  fmi.yaml                  significado de cada FMI
  j1939/
    spn-110-fmi-0.yaml      um arquivo por combinação SPN + FMI
schema/
  codigo.schema.json        regras que todo arquivo precisa seguir
```

Exemplo de código:

```yaml
spn: 110
fmi: 0
sistema: arrefecimento
componente: Temperatura do líquido de arrefecimento do motor
descricao: A temperatura do líquido de arrefecimento passou do limite crítico.
causas_provaveis:
  - Colmeia do radiador obstruída por palha ou poeira
verificacoes:
  - Limpar a colmeia do radiador e as telas de proteção
severidade: critica
fabricantes: [generico]
fontes: [experiencia-campo]
```

## Como contribuir

Leia o [CONTRIBUTING.md](CONTRIBUTING.md). Em resumo: crie um arquivo novo em `dados/j1939/`, escreva com suas palavras e abra um pull request.

## Aviso

As informações servem como ponto de partida para o diagnóstico. Sempre consulte o manual da sua máquina e um profissional qualificado antes de fazer reparos.

## Licença

- Código: [MIT](LICENSE)
- Dados (pasta `dados/`): [CC BY 4.0](LICENSE-DADOS.md)
