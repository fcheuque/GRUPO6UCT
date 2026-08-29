from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

T = TypeVar('T')

class ApiResponse(BaseModel, Generic[T]):
    success: bool         
    statusCode: int       
    message: str          
    data: Optional[T]     

def api_success(data: T, message: str = "Operación exitosa", status_code: int = 200):
    return ApiResponse(success=True, statusCode=status_code, message=message, data=data)

async def global_exception_handler(request: Request, exc: Exception):
    status_code = getattr(exc, "status_code", 500)
    message = getattr(exc, "detail", str(exc))
    
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "statusCode": status_code,
            "message": message,
            "data": None
        }
    )
