from flask import Flask, jsonify, abort, request
from entities import Usuarios
app = Flask(__name__)

# instancio mi clase y creo un objeto
usuarios = Usuarios()
usuarios.add_member({"id": 1, "name": "Ana", "email": "ana@email.com"})
usuarios.add_member({"id": 2, "name": "Luis", "email": "luis@email.com"})
usuarios.add_member({"id": 3, "name": "Marta", "email": "marta@email.com"})
usuarios.add_member({"id": 4, "name": "Pedro", "email": "pedro@email.com"})
usuarios.add_member({"id": 5, "name": "Sofía", "email": "sofia@email.com"})


@app.route('/')
def hello_word():
    response = {'message': 'Servidor levantado'}
    return jsonify(response), 200


@app.route('/users', methods=['GET'])
def get_all_users():

    return jsonify(usuarios.get_all_members())


@app.route('/user/<int:user_id>')
def get_user_by_id(user_id):
    try:
        user = usuarios.get_one_member(user_id)

        if user is None:
            abort(404, description="No existe el usuario")

        return jsonify(user), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 404


@app.route('/user', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        abort(400, description="DATOS NO VALIDOS")
    new_id = max(u['id'] for u in usuarios.miembros) + \
        1 if usuarios.miembros else 1

    new_user = {
        'id': new_id,
        'name': data['name'],
        'email': data['email']
    }

    usuarios.add_member(new_user)

    return jsonify(new_user), 201


@app.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()

    if not data or 'name' not in data or 'email' not in data:
        abort(400, description="DATOS NO VALIDOS")

    user = next((user for user in users if user['id'] == user_id), None)
    if user is None:
        abort(404, description='Usuaruio no encontrado')

    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])

    return jsonify(user), 200


@app.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user_by_id(user_id):
    global users
    user = next((user for user in users if user['id'] == user_id), None)
    if user is None:
        abort(404, description='Usuaruio no encontrado')

    users_filtered = [user for user in users if user['id'] != user_id]
    users = users_filtered
    return jsonify(user), 200


if __name__ == '__main__':
    app.run(debug=True)
