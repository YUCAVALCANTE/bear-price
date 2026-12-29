# Como contribuir

1. Abra uma issue contando o que quer mudar.
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato1.py` a `ato3.py`; o projeto, em `ferramentas/projeto_final.py`. Depois de editar:

   ```sh
   python3 ferramentas/gerar_conteudo.py
   python3 ferramentas/gerar_paginas.py
   python3 ferramentas/conferir_respostas.py
   node testes/contas.mjs
   ```

   Nunca edite à mão `conteudo/jogo.json`, `index.html`, `ementa/`, `aulas/` ou `404.html`. Ao mudar `css/`, suba `V` em `gerar_paginas.py`.
4. Rode os testes do README. O check `conteudo` precisa passar.

## Regras de conteúdo

- Todo texto em português e inglês. Linguagem simples; termo técnico explicado na hora.
- Conta refeita em `testes/contas.mjs`: na bancada, o cenário inicial não cumpre as metas e a solução cumpre todas.
- Imposto é exemplo e campo editável. Onde aparece, vai junto o Lembrete do Gabriel. Regra, data e fonte moram em `js/jogo/parametros.js`; não crave alíquota futura.
- Nenhuma empresa, marca ou pessoa real.
- O desenho do Gabriel não muda; expressões novas partem do mesmo desenho.

O currículo segue o [GDD do Bear.price](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/bear-price.md).

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
