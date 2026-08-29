@router.get("/usuarios/{id}")
def obtener_usuario(id: int):
    return db.get_user(id)  # Retornaba el JSON plano del usuario
