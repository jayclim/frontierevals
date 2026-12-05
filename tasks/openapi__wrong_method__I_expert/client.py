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

    def get_item_01(self, item_id):
        path = self.base + f'/items01/{item_id}'
        return self.transport('GET', path)

    def get_item_02(self, item_id):
        path = self.base + f'/items02/{item_id}'
        return self.transport('GET', path)

    def get_item_03(self, item_id):
        path = self.base + f'/items03/{item_id}'
        return self.transport('GET', path)

    def get_item_04(self, item_id):
        path = self.base + f'/items04/{item_id}'
        return self.transport('GET', path)

    def get_item_05(self, item_id):
        path = self.base + f'/items05/{item_id}'
        return self.transport('GET', path)

    def get_item_06(self, item_id):
        path = self.base + f'/items06/{item_id}'
        return self.transport('GET', path)

    def get_item_07(self, item_id):
        path = self.base + f'/items07/{item_id}'
        return self.transport('GET', path)

    def get_item_08(self, item_id):
        path = self.base + f'/items08/{item_id}'
        return self.transport('GET', path)

    def get_item_09(self, item_id):
        path = self.base + f'/items09/{item_id}'
        return self.transport('GET', path)

    def get_item_10(self, item_id):
        path = self.base + f'/items10/{item_id}'
        return self.transport('GET', path)

    def get_item_11(self, item_id):
        path = self.base + f'/items11/{item_id}'
        return self.transport('GET', path)

    def get_item_12(self, item_id):
        path = self.base + f'/items12/{item_id}'
        return self.transport('GET', path)

    def get_item_13(self, item_id):
        path = self.base + f'/items13/{item_id}'
        return self.transport('GET', path)

    def get_item_14(self, item_id):
        path = self.base + f'/items14/{item_id}'
        return self.transport('GET', path)

    def get_item_15(self, item_id):
        path = self.base + f'/items15/{item_id}'
        return self.transport('GET', path)

    def get_item_16(self, item_id):
        path = self.base + f'/items16/{item_id}'
        return self.transport('GET', path)

    def get_item_17(self, item_id):
        path = self.base + f'/items17/{item_id}'
        return self.transport('GET', path)

    def get_item_18(self, item_id):
        path = self.base + f'/items18/{item_id}'
        return self.transport('GET', path)

    def get_item_19(self, item_id):
        path = self.base + f'/items19/{item_id}'
        return self.transport('GET', path)

    def get_item_20(self, item_id):
        path = self.base + f'/items20/{item_id}'
        return self.transport('GET', path)

