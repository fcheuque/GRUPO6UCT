@router.get("/usuarios/{id}")
def obtener_usuario(id: int):
    usuario = db.get_user(id)

    # Retornas cumpliendo exactamente la estructura definida
    return {
        "success": True,
        "statusCode": 200,
        "message": "Usuario obtenido exitosamente",
        "data": usuario
    }
