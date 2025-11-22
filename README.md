# DALL-E OpenAI Image Generator

A web app to generate images from text prompts using OpenAI's DALL-E API, built with FastAPI and a Bootstrap frontend.

## Features
- Generate images from text prompts using DALL-E
- Simple web interface (Bootstrap)
- FastAPI backend

## How to Get Your OpenAI API Key

### Step 1: Create an OpenAI Account
1. Go to [OpenAI's website](https://platform.openai.com/)
2. Sign up for an account or log in if you already have one

### Step 2: Navigate to API Keys Section
1. Once logged in, go to: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Or navigate: **Settings** → **API keys** from the dashboard

### Step 3: Create a New API Key
1. Click **"Create new secret key"** button
2. Give your key a name (optional, e.g., "DALL-E Image Generator")
3. Click **"Create secret key"**
4. **IMPORTANT**: Copy the API key immediately - you won't be able to see it again!
5. The key will look like: `sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

### Step 4: Add Credits to Your Account
1. Go to [Billing](https://platform.openai.com/account/billing)
2. Add payment method and credits (OpenAI charges per API call)
3. DALL-E pricing: Check current rates at [OpenAI Pricing](https://openai.com/pricing)

### Step 5: Use Your API Key
1. Open `main.py` in your project
2. Find the line: `openai.api_key = ""`
3. Paste your API key between the quotes: `openai.api_key = "sk-proj-your-key-here"`
4. **⚠️ SECURITY WARNING: Never commit your API key to GitHub!**
   - Make sure `main.py` with your actual API key is NOT committed
   - The current `main.py` in the repo has an empty API key field
   - Consider using environment variables for better security (see below)

### Alternative: Using Environment Variables (Recommended for Production)

For better security, you can use environment variables instead of hardcoding the API key:

1. **Create a `.env` file** in your project root:
   ```
   OPENAI_API_KEY=sk-proj-your-key-here
   ```

2. **Install python-dotenv:**
   ```bash
   pip install python-dotenv
   ```

3. **Update `main.py`** to use environment variables:
   ```python
   import os
   from dotenv import load_dotenv
   
   load_dotenv()
   openai.api_key = os.getenv("OPENAI_API_KEY")
   ```

4. **Add `.env` to `.gitignore`** (already included)

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/oscillationrecordz/Dall-e.git
   cd Dall-e
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv env
   # On Windows:
   .\env\Scripts\activate
   # On Unix or MacOS:
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set your OpenAI API key**
   - Edit `main.py` and set your OpenAI API key in `openai.api_key` (see instructions above)

## Running the App

```
uvicorn main:app --reload
```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Usage
- Enter a prompt in the web interface and click "Generate Image".
- The generated image will appear below the prompt box.

## Notes
- Requires an OpenAI API key with DALL-E access.
- For production, restrict CORS and secure your API key.

## License
MIT 