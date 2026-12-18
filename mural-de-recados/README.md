# Mural de Recados

Aplicação web em Flask (Python) em que o usuário escreve e vê recados, com os dados guardados em banco SQLite.

## Rodar no computador

    pip install -r requirements.txt
    python app.py

Abra http://localhost:5000

## Publicação

Publicado no Railway com o comando: `gunicorn --bind 0.0.0.0:$PORT app:app`
