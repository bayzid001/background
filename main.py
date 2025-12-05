from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from rembg import remove, new_session
from PIL import Image
import io

app = FastAPI(title="Background Remover API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the lightweight model session at startup
# "u2netp" is the lightweight version (much faster, less memory)
model_name = "u2netp"
session = new_session(model_name)

@app.get("/")
def home():
    return {"message": "Background Removal API is running. POST images to /remove-bg"}

@app.post("/remove-bg")
async def remove_background(file: UploadFile = File(...)):
    try:
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")

        image_data = await file.read()
        
        # Use the pre-loaded lightweight session
        output_data = remove(image_data, session=session)

        return Response(content=output_data, media_type="image/png")

    except Exception as e:
        print(f"Error: {e}") # Log error to console
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
