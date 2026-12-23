from fastapi import APIRouter

from api.v1.endpoints.member import router as member_router

api_router = APIRouter()

api_router.include_router(member_router)