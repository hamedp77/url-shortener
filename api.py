from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import engine
from models import Url

app = FastAPI()


@app.get('/{short_code}')
async def redirect(short_code):
    with Session(engine) as session:
        query = select(Url).where(Url.short_code == short_code)
        res = session.scalars(query).one_or_none()
        if res:
            res.clicks += 1
            session.commit()
            if res.original_url.startswith('http://') or res.original_url.startswith('https://'):
                return RedirectResponse(res.original_url, 302)
            else:
                return RedirectResponse('https://' + res.original_url, 302)
        else:
            return HTTPException(404)
