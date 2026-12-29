![Padaria do Gabriel: o urso-de-óculos confeiteiro ao lado de seis cantos da padaria feitos de biscoito e glacê](img/og.jpg)

# Bear.price

**Conheça o custo. Ponha o preço. Asse de novo.** · *Know the cost. Set the price. Bake again.*

Jogo gratuito para aprender **precificação** na padaria do Gabriel, um urso-de-óculos confeiteiro. Faz parte da [Code Fauna](https://yucavalcante.com/code-fauna/).

[Jogar](https://yucavalcante.com/bear-price/) · [Ementa](https://yucavalcante.com/bear-price/ementa/) · [Aulas para ler](https://yucavalcante.com/bear-price/aulas/) · [In English](#in-english)

## O que tem

- **10 mundos, 30 missões e um projeto final**: ficha técnica, contas fixas e variáveis, perdas e hora de trabalho, margem e markup, preço por divisor, imposto e taxas por canal, ponto de equilíbrio, concorrência, descontos e combos, reajuste e tabela de preços.
- **Bancada que faz a conta com você**: oito tipos (ficha, contas, semana, preço, forno, mês, combo e tabela). O preço é um biscoito que se parte em custo, imposto e taxas, e sobra.
- **O Porão, nível avançado e opcional**: 13 missões e um projeto, com dez bancadas novas. Assuntos: elasticidade e curva de lucro, teste de preço, disposição a pagar, versões, pacotes, compra no escuro, preço por horário, degraus de atacado, custo de oportunidade, valor do dinheiro no tempo, custo de servir e cascata de preço. Tem contagem e selo próprios; o certificado não depende dele.
- **Cozinha livre**: a pessoa monta a tabela dos próprios produtos, baixa em CSV e imprime. Tudo fica no aparelho.
- **Imposto sempre editável**, com o Lembrete do Gabriel: a regra brasileira está mudando aos poucos e o jogo não substitui um contador.
- Português e inglês, celular e computador, teclado e leitor de tela, sem instalar nada. Certificado gratuito de 15 horas.

## Como rodar

```sh
python3 -m http.server 8765
# abra http://localhost:8765/
```

## Como é feito

HTML, CSS e JavaScript puros, sem etapa de build. O conteúdo é escrito em Python e vira JSON e páginas.

| Pasta | O que tem |
| --- | --- |
| `ferramentas/ato1.py` a `ato3.py`, `projeto_final.py` | missões e projeto, em PT e EN |
| `ferramentas/avancado*.py` | as 14 missões do Porão, em PT e EN |
| `ferramentas/gerar_conteudo.py` | gera `conteudo/jogo.json` |
| `ferramentas/gerar_paginas.py` | gera `index.html`, `ementa/`, `aulas/` e `404.html` |
| `ferramentas/arte/` | a arte de biscoito e glacê, desenhada por código |
| `js/jogo/contas.js` | toda a matemática, em funções puras |
| `js/jogo/parametros.js` | impostos, leis, fontes e data de conferência |
| `supabase/esquema.sql` | tabela do progresso para quem usa a conta opcional |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir
python3 ferramentas/gerar_paginas.py --conferir
python3 ferramentas/conferir_respostas.py
node testes/contas.mjs    # os números e todas as bancadas
node testes/textos.mjs
npm install --no-save playwright axe-core
node testes/jogo.mjs http://localhost:8765/
node testes/avancado.mjs http://localhost:8765/   # o Porão
node testes/conta.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
```

## In English

**Bear.price** is a free game that teaches **pricing** in the bakery of Gabriel, a spectacled bear who ices cookies. Ten worlds, 30 missions and a final project cover recipe costing, fixed and variable costs, waste, margin and markup, taxes and channel fees, break-even, discounts, price changes and a complete price list. The Cellar adds an optional advanced level: 13 missions and a project. An open kitchen lets you price your own products; nothing you type leaves your device. Play at <https://yucavalcante.com/bear-price/?lang=en>.

## Licença

Código sob [AGPL-3.0](LICENSE). Textos e imagens sob [CC BY-NC-SA 4.0](LICENSE-CONTEUDO). Criado por [Yury Cavalcante](https://yucavalcante.com/).
