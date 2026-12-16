from fastapi import APIRouter

from app.api.routes.auth import router as auth_router
from app.api.routes.cart import router as cart_router
from app.api.routes.product import router as product_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(product_router)
api_router.include_router(cart_router)
