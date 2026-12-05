# Gerador-de-Senhas-Python-Semanapy

## 🔐 Sistema Gerador de Senhas

Projeto desenvolvido em Python como parte do desafio **Semanapy**, com o objetivo de praticar lógica de programação, funções e manipulação de strings.

## Funcionalidades

- **Geração de senhas aleatórias:** Cria senhas personalizadas com letras maiúsculas, minúsculas, números e símbolos.
- **Criação manual:** Permite que o usuário defina sua própria senha.
- **Avaliação de segurança:** Classifica as senhas como fracas, médias ou fortes.
- **Menu interativo:** Permite escolher entre gerar uma senha, criar uma personalizada ou sair do sistema.

## ⚙️ Funcionamento

O sistema utiliza as bibliotecas `secrets` e `string` para gerar senhas aleatórias com diferentes tipos de caracteres.

A função `gerar_senha_aleatoria()` cria senhas de acordo com o tamanho escolhido pelo usuário.

A função `avaliar_forca_senha()` verifica a presença de letras maiúsculas, minúsculas, números e símbolos, classificando o nível de segurança da senha.

Já a função `criar_senha_manual()` permite inserir uma senha personalizada, verificando seu tamanho mínimo e apresentando sua classificação.

Por fim, a função `menu()` organiza as opções e controla a execução do programa.

## Tecnologias utilizadas

- Python
- Biblioteca `secrets`
- Biblioteca `string`

## Como executar

1. Certifique-se de ter o Python instalado.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute o comando:

```bash
python gerador_de_senhas.py
```

## 🎯 Objetivo do projeto

Praticar conceitos fundamentais de Python, desenvolver o raciocínio lógico e aprimorar habilidades na construção de soluções utilizando programação.
