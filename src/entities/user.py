class Usuarios:
    def __init__(self):
        self.miembros = []

    def get_all_members(self):
        return self.miembros

    def get_one_member(self, id):
        user = next(
            (user for user in self.miembros if user['id'] == id), None)
        return user

    def add_member(self, user):
        self.miembros.append(user)
        return f"Miembro {user['name']} agregado"

    def edit_member(self, id, user):
        for i, miembro in enumerate(self.miembros):
            if (miembro['id'] == id):
                self.miembros[i] = user
                return user

    def delete_member(self, id):
        for i, miembro in enumerate(self.miembros):
            if (miembro['id'] == id):
                return self.miembro.pop(i)
