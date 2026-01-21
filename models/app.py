from flask import Flask
from database import database
from controllers.rotas import tarefa_bp

app = flask(_name_)

app.register_blueprint(terefa_bp)

if __name__ == 'main':
    database.init_database()

    print('servidor rodando na porta 5000!')
    app.run(debug=true)