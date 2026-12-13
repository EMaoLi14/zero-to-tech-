from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
profile = {
    "heroTitle": "关于我",
    "heroSubtitle": "项目,创意,灵感,心得,我的作品",
}

class AnalyzeRequest(BaseModel):
    text: str

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    return {
        "text":req.text ,
        "score": 0.5,
        "lable": "偏平静",
        "pingyin": "(以后再写)",
    }

@app.get("/api/profile")
def get_profile():
    return profile




# if __name__ == '__main__':
#     import uvicorn
#     uvicorn.run(app,host="0.0.0.0",port=8000)
