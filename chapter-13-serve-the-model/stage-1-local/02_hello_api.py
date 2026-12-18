# Lesson 2 · Your first web API, in 10 lines.
#
#     python3 chapter-13-serve-the-model/stage-1-local/02_hello_api.py
#
# Then open http://127.0.0.1:8001/hello?name=Ada in your browser,
# and http://127.0.0.1:8001/docs for the page FastAPI writes for you.
# Stop it with Ctrl + C.
import uvicorn
from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")                 # when someone visits /hello ...
def hello(name: str = "world"):    # ... run this, with ?name=... from the address
    return {"message": f"Hello, {name}!"}   # a dict comes back as JSON


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)
