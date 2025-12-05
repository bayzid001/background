from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from rembg import remove
from PIL import Image
import io

app = FastAPI(title="Background Remover API")

# Enable CORS (Cross-Origin Resource Sharing)
# This is crucial for your future website to be able to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your website's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Background Removal API is running. POST images to /remove-bg"}

@app.post("/remove-bg")
async def remove_background(file: UploadFile = File(...)):
    """
    Accepts an image file, removes the background, and returns the PNG.
    """
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")

        # Read the image file
        image_data = await file.read()
        
        # Remove background using rembg
        # output is in bytes
        output_data = remove(image_data)

        # Return the processed image as a PNG response
        return Response(content=output_data, media_type="image/png")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)