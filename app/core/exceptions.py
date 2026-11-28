from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class DomainError(Exception):
    def __init__(self,detail:str,*,status_code:int=500,title:str="Internal error",error_type:str="errors/internal"):
        super().__init__(detail)
        self.detail = detail
        self.status_code = status_code
        self.title = title
        self.error_type = error_type


class NotFoundError(DomainError):
    def __init__(self, detail: str="Resource RED LIGHT")->None:
        super().__init__(detail, status_code=404, title="RESOURCE NOT HERE MARIO", error_type="errors/not_found")

class ConflictError(DomainError):
    def __init__(self, detail: str="CuckFlict error ")->None:
        super().__init__(detail, status_code=409, title="CONFLICT ERROR", error_type="errors/conflict")




def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def domain_error_handler(request: Request, exc: DomainError) -> JSONResponse:
        if not isinstance(exc, DomainError):
            raise exc
        return JSONResponse(
             status_code=exc.status_code,
             media_type="application/problem+json",
             content={
                 "title": exc.title,
                 "detail": exc.detail,
                 "type": exc.error_type,
                 "status": exc.status_code,
                 "instance": str(request.url)
             }
        )


