from fastapi import FastAPI
from pathlib import Path

SERVICE_VERSION= Path(__file__).with_name("version.txt").read_text().strip()

app = FastAPI(title='Admin Service (Service1)', version=SERVICE_VERSION)


@app.get("/health")
def health():
    return {
    "status": "ok",
    "service": "Admin Service (Service1)",
    "version": SERVICE_VERSION,
}
