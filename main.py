from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

posts = [
    {"title": "First Post", "content": "Hello, this is my first journal post."}
]

@app.get("/", response_class=HTMLResponse)
def read_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "posts": posts
        }
    )

@app.post("/posts")
def create_post(title: str = Form(...), content: str = Form(...)):
    posts.insert(0, {"title": title, "content": content})
    return RedirectResponse(url="/", status_code=303)