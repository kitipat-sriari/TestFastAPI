from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import MS365,MS365Post,WebRoot_BK1

# อันนี้ต้องมี
app = FastAPI()

# คำสั่งในการ Run : 
# python -m uvicorn  main_mpp:app  --port 8888 --reload
# Defaul port คือ 8000 ถ้าต้องการเปลี่ยน Port ในการรัน ใช้คำสั่งนี้ต่อท้าย --port 8888
# http://localhost:8000/docs#/ สำหรับดูและทดสอบ

# ให้เรียกใช้งานจากภายนอกได้ (แต่ยังไม่ Work นะ)
origins = [
    "http://localhost:8080",
    "https://localhost:8000",
    "http://gbsmngNBC:8000",
    "*"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# แอฟทำงานจากตรงนี้
# เรียก การทำงานจาก File CheckMS365.py,WebRoot.py
app.include_router(MS365.router)
app.include_router(MS365Post.router)
app.include_router(WebRoot_BK1.router)


@app.get("/")
def root():
    return {"message": "FastAPI By Python is Running ..."}