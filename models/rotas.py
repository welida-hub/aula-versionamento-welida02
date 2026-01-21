from flask import Blueprint
from tarefa import *

tarefa_bp = blueprint('tarefas',_name_)

@tarefa_bp.route('/tarefas',methods=['post'])
def criar_tarefa():
    dados = request.json

    nova_tarefa = tarefa(titulo=dados['titulo'])

    nova_tarefa.save()
    
    return jsonify(nova_tarefa.to_dict()), 201
