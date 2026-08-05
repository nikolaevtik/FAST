from fastapi import FastAPI
from routers.task import router as tasks_router
#from router import router_tasks, router_users
import uvicorn
# from fastapi import FastAPI, 
# from pydantic import BaseModel
# from typing import Optional
# import uvicorn


app = FastAPI()
app.include_router(tasks_router)
#app.include_router(router_users)





if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
