from datetime import datetime

def success_response(
    status_code,
    message,
    data,
    path
):
    return {
        "statusCode":status_code,
        "message":message,
        "data":data,
        "error":None,
        "timestamp":datetime.utcnow().isoformat(),
        "path":path
    }


def error_response(
    status_code,
    message,
    error,
    path
):
    return {
        "statusCode":status_code,
        "message":message,
        "data":None,
        "error":error,
        "timestamp":datetime.utcnow().isoformat(),
        "path":path
    }