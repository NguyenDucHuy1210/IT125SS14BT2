from my_fastapi_project.app.routers.student import router
from my_fastapi_project.app.database import Base, engine
from fastapi import FastAPI

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)



