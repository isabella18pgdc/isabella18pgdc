# Como atualizar o perfil quando eu terminar um projeto novo

O perfil se monta sozinho a partir do `projects.json`. Não edito os READMEs na mão.

## Passo a passo

1. Abro o `projects.json` e acrescento um bloco novo no fim da lista, no mesmo formato dos outros:
   - `name`: nome do repositório
   - `icon`: nome do ícone em `assets/card-icons/` (sem o `.png`)
   - `repo`: link do repositório no GitHub
   - `en` e `pt`: `kind` (tipo do projeto, em maiúsculas), `desc` (1 ou 2 linhas), `tags` (lista curta) e `details` (os bullets que abrem no "detalhes")

2. Rodo no terminal, na pasta do perfil:

   ```
   python scripts/build_profile.py
   ```

   Isso gera os cards (inglês e português) em `assets/projects/` e reescreve a seção de projetos e os `<details>` nos dois READMEs.

3. Confiro no preview do VS Code (Ctrl+Shift+V) e faço o commit.

## Primeira vez (instalar as dependências)

```
pip install pillow numpy
```

## Ícone de ferramenta nova

Se o projeto novo usar uma ferramenta que ainda não tem ícone em `assets/card-icons/`, eu peço o ícone pronto (um PNG rosa, fundo transparente) e coloco nessa pasta com o nome que vou usar no `projects.json`. O resto o script faz.

A ordem dos cards na grade segue a ordem do `projects.json`. O número "PROJECT / NN" é a posição na lista.
