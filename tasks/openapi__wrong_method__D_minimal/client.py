class Client:
    def __init__(self, transport):
        self.transport = transport
        self.base = '/api/v1'

    def get_user(self, user_id):
        path = self.base + f'/users/{user_id}'
        return self.transport('POST', path)

    def delete_user(self, user_id):
        path = self.base + f'/users/{user_id}'
        return self.transport('DELETE', path)

    def list_users(self):
        path = self.base + f'/users'
        return self.transport('GET', path)

