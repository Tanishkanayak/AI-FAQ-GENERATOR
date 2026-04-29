from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv
import logging

load_dotenv()

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_actual_api_key_here":
    logger.warning("GEMINI_API_KEY not set or is placeholder. Please add your API key to .env file")
    api_key_status = False
else:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        api_key_status = True
        logger.info("Google Gemini API configured successfully")
    except Exception as e:
        logger.error(f"Failed to configure Gemini API: {e}")
        api_key_status = False

def validate_input(text):
    """Validate user input"""
    if not text or len(text.strip()) == 0:
        return False, "Please enter company/product information"
    if len(text) < 10:
        return False, "Input too short. Please provide more details (at least 10 characters)"
    if len(text) > 5000:
        return False, "Input too long. Maximum 5000 characters allowed"
    return True, "Valid"

def generate_faqs(company_text):
    """Generate FAQs using Gemini API"""
    if not api_key_status:
        return None, "API key not configured. Please add GEMINI_API_KEY to .env file"
    
    try:
        prompt = f"""You are an expert FAQ creator for businesses.

Based on the following company/product information, generate exactly 8 professional customer FAQs with clear answers.

Company Information:
{company_text}

Generate the FAQs in this exact format:
Q1: [Question]
A1: [Answer]

Q2: [Question]
A2: [Answer]

[Continue for Q3-Q8]

Requirements:
- Make questions clear and customer-focused
- Provide detailed, helpful answers
- Cover common concerns and benefits
- Use professional language
- Each answer should be 2-3 sentences"""

        logger.info("Sending request to Gemini API...")
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                max_output_tokens=2048,
            )
        )
        
        if response and response.text:
            logger.info("FAQ generation successful")
            return response.text, None
        else:
            return None, "Failed to generate FAQs. Please try again."
            
    except Exception as e:
        logger.error(f"Error generating FAQs: {str(e)}")
        return None, f"Error: {str(e)}"

@app.route("/", methods=["GET", "POST"])
def index():
    faqs = ""
    error_message = ""
    success_message = ""

    if request.method == "POST":
        company_text = request.form.get("company_text", "").strip()
        
        # Validate input
        is_valid, message = validate_input(company_text)
        if not is_valid:
            error_message = message
        else:
            # Generate FAQs
            faqs, error = generate_faqs(company_text)
            if error:
                error_message = error
            else:
                success_message = "✅ FAQs generated successfully!"

    return render_template(
        "index.html",
        faqs=faqs,
        error_message=error_message,
        success_message=success_message,
        api_configured=api_key_status
    )

@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "api_configured": api_key_status
    })

@app.errorhandler(404)
def not_found(error):
    return render_template("index.html", error_message="Page not found"), 404

@app.errorhandler(500)
def server_error(error):
    logger.error(f"Server error: {error}")
    return render_template("index.html", error_message="Server error occurred"), 500

if __name__ == "__main__":
    app.run(debug=True)