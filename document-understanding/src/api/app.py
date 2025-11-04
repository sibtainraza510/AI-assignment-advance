
################################################################
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from src.inference.resume_predict import analyze_resume

app = FastAPI(title="Document Understanding + Resume Scorer")


@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/predict")
async def predict_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return JSONResponse(content={"error": "Only PDF files allowed"}, status_code=400)

    file_bytes = await file.read()
    result = analyze_resume(file_bytes)
    return JSONResponse(content=result)




































## commented code 




# src/api/app.py
# from fastapi import FastAPI, File, UploadFile
# from fastapi.responses import JSONResponse

# app = FastAPI(title="Document Understanding API")

# @app.get("/health")
# async def health():
#     return {"status": "ok"}

# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     # placeholder logic: save uploaded file and return dummy JSON
#     import shutil, os
#     tmp_dir = os.path.join(os.getcwd(), "tmp_uploads")
#     os.makedirs(tmp_dir, exist_ok=True)
#     tmp_path = os.path.join(tmp_dir, file.filename)
#     with open(tmp_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)
#     # In your real code, call your inference.predict.predict_single(tmp_path)
#     return JSONResponse(content={
#         "document_type": "unknown",
#         "fields_extracted": {},
#         "decision": "NotImplemented",
#         "confidence_score": 0.0,
#         "explainability_map": None
#     })

