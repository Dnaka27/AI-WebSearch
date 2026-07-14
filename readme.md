# AI Web Search

Aplicação web para pesquisar qualquer assunto usando IA com busca em tempo real na web, powered by Google Gemini API + Google Search grounding.

---

## Technologies

![Python](https://img.shields.io/badge/Python-1F2194?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini%20API-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)

---

## About

Usa a API do Gemini com a ferramenta `GoogleSearch` para responder qualquer pergunta com informações atualizadas da web. O modelo retorna a resposta em Markdown junto com a lista de fontes consultadas (grounding metadata), e o resultado pode ser exportado em Markdown ou PDF.

---

## Installation

```bash
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto (veja `.env.example`):

```env
GEMINI_API_KEY=your_api_key_here
```

Obtenha sua chave em [Google AI Studio](https://aistudio.google.com/).

Rode a aplicação:

```bash
streamlit run app.py
```

Se preferir não usar `.env`, a chave também pode ser informada diretamente na barra lateral da aplicação.

---

## Project structure

```
app.py            # Interface Streamlit
src/search.py      # Cliente Gemini + busca web (grounding)
src/export.py       # Exportação para Markdown e PDF
```

---

## License

This project is licensed under the MIT License.

---

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-78d?style=for-the-badge&logo=linkedin&logoColor=0A0AAF)](https://www.linkedin.com/in/diogo-oike-kanefuku-23639b223/)
[![E-mail](https://img.shields.io/badge/-Email-e9a?style=for-the-badge&logo=gmail&logoColor=E94D5F)](mailto:diogooikejapan@gmail.com)
