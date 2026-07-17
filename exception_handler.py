from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
from response import error_response

async def http_exception_handler(
    request:Request,
    exc:HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(
            exc.status_code,
            "Request Failed",
            exc.detail,
            request.url.path
        )
    )