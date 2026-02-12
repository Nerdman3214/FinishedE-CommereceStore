from fastapi import FastAPI
from app.auth.routes import router as auth_router
from app.products.routes import router as product_router
from app.cart.routes import router as cart_router
from app.orders.routes import router as orders_router

app = FastAPI(title="E-Commerce Store API")

# Include routers
app.include_router(auth_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(orders_router)


@app.get("/")
async def root():
    return {"message": "Welcome to E-Commerce Store API"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
