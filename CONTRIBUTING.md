# Como contribuir com o AgroDTC

Obrigado por ajudar! Qualquer pessoa que mexe com máquina agrícola pode contribuir: mecânico, operador, produtor, estudante ou desenvolvedor.

## Regra principal: escreva com suas palavras

Não copie textos da norma SAE J1939 nem de manuais de fabricantes. Esses documentos têm direitos autorais. Descreva a falha do jeito que você explicaria para um colega na oficina. A experiência de campo é o que dá valor ao projeto.

## Adicionar um código

1. Crie um arquivo em `dados/j1939/` com o nome `spn-<numero>-fmi-<numero>.yaml`, por exemplo `spn-190-fmi-2.yaml`.
2. Preencha os campos seguindo o modelo de `dados/j1939/spn-110-fmi-0.yaml`.
3. Em `fabricantes`, use `generico` se o código vale para qualquer marca, ou o nome da marca em minúsculas e com hífen (por exemplo `massey-ferguson`, `john-deere`).
4. Em `fontes`, informe de onde veio a informação: `experiencia-campo` ou um link público.
5. Abra um pull request explicando a origem da informação.

## Campos

| Campo | Obrigatório | O que é |
|---|---|---|
| `spn` | sim | Número do parâmetro (0 a 524287) |
| `fmi` | sim | Modo de falha (0 a 31) |
| `sistema` | sim | Ex.: `motor`, `arrefecimento`, `hidraulico` (lista completa no schema) |
| `componente` | sim | Peça ou parâmetro afetado |
| `descricao` | sim | O que a falha significa, em linguagem simples |
| `causas_provaveis` | sim | Lista, da causa mais comum para a menos comum |
| `verificacoes` | sim | O que conferir, na ordem em que vale a pena testar |
| `severidade` | sim | `baixa`, `media`, `alta` ou `critica` |
| `fabricantes` | sim | Marcas onde o código aparece |
| `fontes` | sim | Origem da informação |
| `observacoes` | não | Dicas extras, modelos específicos etc. |

## Corrigir um código existente

Abra um pull request alterando o arquivo e conte, na descrição, por que a correção faz sentido.

## Dúvidas

Abra uma issue.
