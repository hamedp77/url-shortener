import datetime
import random
import re
import string

import streamlit as st
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import engine
from models import Url

BASE_URL = 'http://localhost:8000/'

st.set_page_config(page_title='URL shortener')
st.title('URL Shortener')

first_section = st.empty()
second_section = st.expander('Generated short URLs')


def shorten(url: str) -> str:
    valid_chars = string.ascii_letters + string.digits
    short_code = ''.join(random.choices(valid_chars, k=6))
    now = datetime.datetime.now(datetime.timezone.utc)

    with Session(engine) as session:
        new_url = Url(
            original_url=url,
            short_code=short_code,
            created_at=now,
            expires_at=now+datetime.timedelta(hours=24)
        )
        session.add(new_url)
        session.commit()
    return short_code


def is_valid_url(url: str) -> bool:
    pattern = re.compile(
        r'^(?:http:\/\/|https:\/\/)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(:\d{2,5})?'
        r'(\/[a-zA-Z0-9\-._~:/?#[\]@!$&\'()*+,;=]*)?$'
    )
    return bool(pattern.fullmatch(url))


def render_generated_urls_table():
    global second_section
    with Session(engine) as session:
        query = select(Url.original_url, Url.short_code, Url.clicks)
        all_urls = session.execute(query).all()
    second_section.table(all_urls)


with first_section.form('url-entry-form'):
    col1, col2 = st.columns([2, .35], vertical_alignment='bottom')
    with col1:
        url = st.text_input('Enter a valid URL:', icon='🔗',
                            placeholder='e.g. www.google.com',)
    with col2:
        submitted = st.form_submit_button('Shorten')
    if submitted:
        if not is_valid_url(url):
            st.error('Please enter a valid URL.', width=200)
            render_generated_urls_table()
            st.stop()
        short_code = shorten(url)
        short_url = BASE_URL + short_code
        st.divider()
        col1, col2 = st.columns([1, 2], vertical_alignment='bottom')
        with col1:
            st.markdown('### Your short URL:')
        with col2:
            st.markdown(f'##### {short_url}')

render_generated_urls_table()
