from fastapi import FastAPI

app = FastAPI(title="ShopSense AI")


@app.get("/health")
def health():
    return {"status": "ok"}