from fastapi import FastAPI, status , HTTPException, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel , Field, HttpUrl
from database import get_db
from sqlalchemy.orm import Session
import models
import secrets
import string

app = FastAPI( 
    title="URL Shortened API",
    description="An API to shorten long URL's into short links.",
    version="1.0.0"
    )


class URLCreate(BaseModel):
    original_url : HttpUrl

class URLResponse(BaseModel):
    original_url : HttpUrl
    short_code : str = Field(min_length= 5 ,max_length= 10)
    short_url : HttpUrl


@app.get("/health")
def health():
    return {"app" : "running"}


@app.post("/urls", response_model=  URLResponse , status_code = status.HTTP_201_CREATED)
def create_url( 
    payload : URLCreate ,
    db : Session = Depends(get_db)
):

    while True:

        characters = string.ascii_letters + string.digits
        code= [secrets.choice(characters),
                secrets.choice(characters),
                secrets.choice(characters),
                secrets.choice(characters),
                secrets.choice(characters),
                secrets.choice(characters)
            ]
        short_code = "".join(code)

        code_1 = db.query(models.URL).filter(
             models.URL.short_code == short_code
        ).first()

        if code_1 is None:
            break
    
    new_url = models.URL(original_url = payload.original_url , short_code = short_code)

    try:
        db.add(new_url)
        db.commit()
        db.refresh(new_url)
    except Exception:
        db.rollback()
        raise

    short_url = f"http://localhost:8000/{short_code}"

    return{
        "original_url" : payload.original_url,
        "short_code" : short_code,
        "short_url" : short_url
    }

@app.get("/{short_code}")
def redirect(
        short_code : str,
        db: Session = Depends(get_db)
        ):

    result = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if result is None:
        raise HTTPException(
            status_code = 404,
            detail = "No URL Founded"
        )
    try:
        result.clicks += 1
        db.commit()
    except Exception:
        db.rollback()
        raise

    return RedirectResponse(
        url = result.original_url,
        status_code = 302
    )
