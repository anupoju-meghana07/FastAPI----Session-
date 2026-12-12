#Synchronous Execution and Asynchronous
#Sync-->Func waits for an operation to finish before it continues
#Async-->Can suspend while waiting for an awaitable operation 
"""import time
def task(name):
    #To illustrate basic execution
    time.sleep(2)
    print(name,"Completed")
task("Order for megha:")
task("Order for durga:") 

#Concurrent Mechanism
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,"Completed")
async def main():
    await asyncio.gather(task("Order : A"),task("Order:B"))
asyncio.run(main()) """
#Use async def with non-blocking,awaiting libraries --> FastApi
#FastAPI runs ordinary route func , in a thread pool
#Pydantic --> Python data validation and serialization library 

from fastapi import FastAPI
import uvicorn
#create an obj
app=FastAPI(title="Welcome")
@app.get('/')
def home():
    return {"message":"Welcome to the journey of FastAPI"}
if __name__ == "__main__":
    uvicorn.run(app)


