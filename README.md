# Analiser-de-Sentimentos-
Analisador de sentimentos com verificador de tokens criado durante a aula de Ia Generativa.

# 🎭 Analisador de Sentimentos em Português (PT-BR)

Aplicação interativa desenvolvida com **Streamlit** e **NLTK (VADER)** para análise de sentimentos em textos no idioma português.

---

## 📌 Sobre o Projeto

Esta aplicação fornece uma interface simples para análise de sentimentos em textos digitados pelo usuário. 

Como o lexico `vader_lexicon` do NLTK foi treinado e otimizado para o idioma inglês, a aplicação realiza a tradução automática da entrada do usuário utilizando a biblioteca `deep-translator` antes de calcular a pontuação de sentimento (**compound score**), garantindo alta precisão no resultado.

---

## 🛠️ Tecnologias Utilizadas

- **[Python](https://www.python.org/)** — Linguagem de programação base.
- **[Streamlit](https://streamlit.io/)** — Framework para criação de interfaces web interativas.
- **[NLTK (VADER)](https://www.nltk.org/)** — Biblioteca de Processamento de Linguagem Natural responsável pela análise de sentimento.
- **[Deep Translator](https://deep-translator.readthedocs.io/)** — Tradução automática de Português para Inglês.

---

## 🚀 Como Fazer Funcionar

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.8 ou superior** instalado em sua máquina.

### 2. Estrutura do Projeto
Certifique-se de ter os seguintes arquivos na mesma pasta:
```text
├── app.py
├── requirements.txt
└── README.md
