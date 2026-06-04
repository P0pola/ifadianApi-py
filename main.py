from afdian_api.app import app
from afdian_api.config import settings


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=settings.app_host, port=settings.app_port)
