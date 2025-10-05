def user_infos(user_id):
    return f"""
            SELECT * 
            FROM sheet 
            WHERE user_id = {user_id}
           """

def user_atributes(user_id):
    return f"""
            SELECT * FROM atributes
            WHERE user_id = {user_id}
            """