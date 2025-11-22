from fastapi import FastAPI, HTTPException, Form, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
import openai
import requests
import base64
from fastapi.responses import JSONResponse

# Initialize FastAPI app
app = FastAPI()

# Set OpenAI API key
openai.api_key = "" #Your OpenAI API Key

# Middleware to handle CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this for specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Jinja2 templates
templates = Jinja2Templates(directory="templates")


@app.post("/generate-image")
async def generate_image(prompt: str = Form(...)):
    """
    Generate an image using OpenAI's DALL-E API and return it as base64.
    """
    try:
        # Use the OpenAI Image API for image generation
        response = openai.Image.create(
            model="dall-e-3",
            # model="dall-e-2",
            quality="standard",
            prompt=prompt,
            n=1,  # Number of images to generate
            size= "1024x1024",  # Supported sizes: "256x256", "512x512", or "1024x1024"
        )

        # Extract image URL from the response
        image_url = response['data'][0]['url']

        # Fetch the image from the URL
        image_response = requests.get(image_url)
        if image_response.status_code == 200:
            # Encode image as base64
            img_str = base64.b64encode(image_response.content).decode("utf-8")
            return JSONResponse(content={"prompt": prompt, "image": img_str})
        else:
            raise HTTPException(
                status_code=500,
                detail="Failed to fetch the generated image from the URL.",
            )

    except Exception as openai_error:
        print(openai_error)
        # Handle errors specific to OpenAI API
        raise HTTPException(
            status_code=500,
            detail=f"Error generating image with OpenAI: {openai_error}",
        )


@app.get("/")
async def index(request: Request):
    """
    Render the main HTML page.
    """
    return templates.TemplateResponse("index.html", {"request": request})



