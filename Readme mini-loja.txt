# Mini Loja

Projeto de estudo em Python que simula a compra de um produto em uma loja, com controle de estoque.

## O que o programa faz

1. Pede o nome do produto e a quantidade desejada.
2. Busca o produto no estoque (ignora espaços nas pontas e diferença entre maiúsculas e minúsculas).
3. Valida o pedido, nesta ordem:
   - produto inexistente: `Produto não encontrado`
   - quantidade menor ou igual a zero: `Quantidade inválida`
   - estoque menor que o pedido: `Estoque insuficiente`
4. Se tudo estiver certo, aprova a compra, calcula o valor total e atualiza o estoque.

## Conceitos praticados

- Funções e retorno de valores
- Listas e dicionários
- Laço `for` e condicionais (`if`, `elif`, `else`)
- Métodos de texto (`strip`, `lower`, `title`)
- Entrada de dados com `input`
- Formatação de texto com f-strings

## Como executar

Requer Python 3.

```bash
python mini_loja.py
```

## Exemplo de uso

```
Digite o nome do produto que deseja buscar: mouse
Digite a quantidade desejada: 2
Compra aprovada: 2x Mouse = R$100.00
Estoque restante de Mouse: 8
```

## Próximos passos

- Tratar erros de digitação (por exemplo, texto no lugar da quantidade) com `try/except`.
- Permitir várias compras na mesma execução.
- Ler o estoque de um arquivo CSV.