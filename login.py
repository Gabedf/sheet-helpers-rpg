import polars as pl

class Login:
    def __init__(self, users, username, password):
        self.users    = users
        self.username = username
        self.password = password

    def check_login(self):
        return not self.users.filter(pl.col("username") == self.username).is_empty()
    
    def check_password(self):
        stored_password = self.users.filter(pl.col("username") == self.username).select(pl.col("password")).to_series()[0]
        
        if stored_password != self.password:
            return False
        else:
            return True
        
    def message_login(self):
        if not self.check_login():
            return "Usuário não encontrado"
        else:
            return "Login bem-sucedido" if self.check_password() else "Senha incorreta"
        
    def validate_login(self):
        return True if self.message_login() == 'Login bem-sucedido' else False