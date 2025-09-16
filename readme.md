# Pesquisa de Notícias com Google Gemini

Este projeto utiliza a API **Google Gemini** em conjunto com a ferramenta **Google Search** para buscar notícias atualizadas sobre um tópico informado pelo usuário.  
O código foi desenvolvido em **Python** e estruturado em um **Jupyter Notebook** para facilitar a leitura e análise.

---

## 1. Requisitos

- Python 3.9 ou superior
- Conta no [Google AI Studio](https://aistudio.google.com/) para gerar a chave de API do Gemini

### Instalação das dependências

```bash
pip install -r requirements.txt
```

---

## 2. Configuração do ambiente

Crie um arquivo `.env` na raiz do projeto com a seguinte variável:

```env
GEMINI_API_KEY="sua_chave_api_aqui"
```

---

## 3. Estrutura do projeto

```
.
├── notebook.ipynb        # Notebook principal
├── requirements.txt      # Dependências do projeto
├── .gitignore            # Arquivos ignorados pelo git
├── .env                  # Variáveis de ambiente (não versionar)
└── README.md             # Documentação do projeto
```

---

## 4. Execução

1. Inicie o Jupyter Notebook:

```bash
jupyter notebook
```

2. Abra o arquivo `notebook.ipynb`.  
3. Execute as células na ordem.  
4. Insira o tópico desejado quando solicitado.  

O modelo irá retornar notícias em formato **Markdown** e, sempre que disponível, as **fontes consultadas**.

---

## 5. Funcionalidades

- Integração com a API Gemini.  
- Uso da ferramenta Google Search para contextualização.  
- Geração de respostas formatadas em Markdown.  
- Extração de fontes citadas via `citation_metadata`.  
- Extração de fontes alternativas via `grounding_metadata`. 

---

## 6. Licença

Este projeto está sob a licença MIT.  
