from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.logging import setup_logging
import logging
from app.api.admin import router as admin_router
from app.api.backtest_history import router as backtest_history_router
from app.api.prices import router as prices_router
from app.api.analytics import router as analytics_router
from app.api.backtest import router as backtest_router
from app.api.portfolio import router as portfolio_router
from app.api.auth import router as auth_router
from app.api.paper_account import router as paper_router
from app.api.paper_orders import router as paper_orders_router
from app.api.paper_positions import router as paper_positions_router
from app.api.paper_portfolio import router as paper_portfolio_router






setup_logging()
logger = logging.getLogger(__name__)
logger.info("Starting Algorithmic Trading Platform backend")

# Create FastAPI application
app = FastAPI(
    title="Algorithmic Trading Platform",
    description="Backend system for market data, analytics, and strategy backtesting",
    version="0.1.0",
)


# ---------------------------
# Global Error Handlers
# ---------------------------

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "Bad Request",
            "message": str(exc),
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation Error",
            "details": exc.errors(),
        },
    )





@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    cleaned_errors = []

    for err in exc.errors():
        err_copy = err.copy()
        if isinstance(err_copy.get("input"), (bytes, bytearray)):
            err_copy["input"] = err_copy["input"].decode(errors="ignore")
        cleaned_errors.append(err_copy)

    return JSONResponse(
        status_code=422,
        content={
            "errors": cleaned_errors,
        },
    )



# ---------------------------
# Routers
# ---------------------------

app.include_router(prices_router)
app.include_router(analytics_router)
app.include_router(backtest_router)
app.include_router(portfolio_router)
app.include_router(backtest_history_router)
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(paper_router)
app.include_router(paper_orders_router)
app.include_router(paper_positions_router)
app.include_router(paper_portfolio_router)
# ---------------------------
# Root / Health Check
# ---------------------------

@app.get("/", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "message": "Trading platform backend is running",
    }
