from login import Login
import polars as pl
from queries import *
from queries import *

class User(Login):  
    def __init__(self):
        super().__init__()
    
    def infos(self):
        return user_infos(self.user_id)
    
    def get_id(self):
        return (self.users.filter(pl.col('username') == self.username)
            .select('id')
            .to_series()[0]
            )

    def get_sheet(self, conn):
        user_id = self.get_id()
        return pl.DataFrame(conn.query(self.user.infos(user_id)))