from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from nopecha.api.requests import RequestsAPIClient
import redis

app = FastAPI(title="Capixa Solver API")

# Initialize NopeCHA client
NOPECHA_API_KEY = os.getenv("NOPECHA_API_KEY")
if not NOPECHA_API_KEY:
    raise ValueError("NOPECHA_API_KEY environment variable is required")

nopecha_client = RequestsAPIClient(NOPECHA_API_KEY)

# Initialize Redis client
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
redis_client = redis.from_url(REDIS_URL, decode_responses=True)


class HCaptchaRequest(BaseModel):
    sitekey: str
    url: str


class CaptchaResponse(BaseModel):
    success: bool
    token: str = None
    error: str = None


@app.get("/")
async def root():
    return {
        "service": "Capixa Solver API",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "balance": "/balance",
            "solve_hcaptcha": "/solve/hcaptcha"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Check Redis connection
        redis_client.ping()
        redis_status = "connected"
    except Exception as e:
        redis_status = f"error: {str(e)}"

    return {
        "status": "healthy",
        "redis": redis_status,
        "nopecha": "configured" if NOPECHA_API_KEY else "not configured"
    }


@app.get("/balance")
async def get_balance():
    """Get NopeCHA account balance"""
    try:
        balance = nopecha_client.status()
        return {
            "success": True,
            "balance": balance
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/solve/hcaptcha", response_model=CaptchaResponse)
async def solve_hcaptcha(request: HCaptchaRequest):
    """
    Solve hCaptcha challenge

    Args:
        sitekey: The hCaptcha site key
        url: The URL where the captcha is located

    Returns:
        CaptchaResponse with token or error
    """
    try:
        solution = nopecha_client.solve_hcaptcha(request.sitekey, request.url)

        if "data" in solution:
            return CaptchaResponse(
                success=True,
                token=solution["data"]
            )
        else:
            return CaptchaResponse(
                success=False,
                error="No token returned from NopeCHA"
            )

    except Exception as e:
        return CaptchaResponse(
            success=False,
            error=str(e)
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
