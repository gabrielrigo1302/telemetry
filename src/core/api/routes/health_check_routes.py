from fastapi import APIRouter
from ..controllers.health_check_controller import get_health_check_controller

health_check_router = APIRouter(prefix="/health_check", tags=["Health Check"])


@health_check_router.get(
    "/",
    status_code=200,
    summary="Health Check",
    description="Endpoint para validar se a API está rodando e disponível",
)
def health_check_endpoint():
    return get_health_check_controller()
