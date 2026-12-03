# 📘 Atividade: Testes de APIs FastAPI

## 🎯 Objetivo

Escreva testes automatizados para verificar os endpoints de uma API FastAPI. Pratique o uso de `pytest`, `TestClient`, asserções e preparação de estado isolado entre testes.

## 📝 Tarefas

### 🛠️ Preparar o ambiente e testar a rota inicial

#### Descrição
Prepare a API criada na atividade Building REST APIs with FastAPI e execute o primeiro teste usando o cliente de testes do FastAPI, sem iniciar um servidor manualmente.

#### Requisitos
O programa concluído deve:

- Instalar as dependências necessárias com `python -m pip install fastapi pytest httpx`.
- Colocar a implementação concluída da API em `main.py` nesta pasta e renomear ou copiar `starter-code.py` para `test_api.py`.
- Executar os testes com `pytest -v test_api.py`.
- Verificar que `GET /` retorna o status `200` e a mensagem JSON esperada.

### 🛠️ Testar criação e listagem de tarefas

#### Descrição
Complete os testes para confirmar que a API cria tarefas e retorna a lista atualizada.

#### Requisitos
O programa concluído deve:

- Verificar que `GET /tasks` retorna uma lista vazia quando não há tarefas.
- Enviar uma tarefa com `POST /tasks` e verificar o status `201`, o título, o estado de conclusão e o ID retornados.
- Verificar que `GET /tasks` inclui a tarefa criada.

### 🛠️ Testar operações e erros

#### Descrição
Complete os testes para buscar, atualizar e remover uma tarefa, além de conferir a resposta para IDs inexistentes.

#### Requisitos
O programa concluído deve:

- Verificar que `GET /tasks/{task_id}` retorna a tarefa correspondente.
- Verificar que `PUT /tasks/{task_id}` atualiza os dados da tarefa.
- Verificar que `DELETE /tasks/{task_id}` retorna o status `204`.
- Verificar que buscar, atualizar ou remover um ID inexistente retorna o status `404`.
- Preparar um estado limpo antes de cada teste para que os resultados não dependam da ordem de execução.