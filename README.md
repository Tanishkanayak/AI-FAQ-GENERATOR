# 🤖 AI FAQ Generator

A smart web application that automatically generates professional customer FAQs using Google's Gemini AI API.

## 🎯 Project Overview

This application demonstrates:
- **Prompt Engineering** - Crafted prompts for quality FAQ generation
- **Automation** - Instant FAQ creation from company information
- **Practical GenAI Usage** - Real-world application of AI
- **Business-Focused Implementation** - Directly useful for companies

## ✨ Features

✅ **AI-Powered FAQ Generation** - Generates 8 professional Q&A pairs  
✅ **Input Validation** - Ensures quality input before processing  
✅ **Error Handling** - Comprehensive error messages and logging  
✅ **Copy to Clipboard** - Easy sharing of generated FAQs  
✅ **Responsive Design** - Works on desktop and mobile  
✅ **API Health Check** - Status endpoint for API configuration  

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- pip package manager

### 2. Installation

Clone the project and install dependencies:

```bash
cd "c:\Users\KIIT\Desktop\AI-FAQ GEN"
pip install -r requirements.txt
```

### 3. Get Your Google Gemini API Key

1. Go to: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### 4. Configure API Key

Edit the `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual API key.

### 5. Run the Application

```bash
flask run
```

Open your browser: **http://127.0.0.1:5000**

## 📝 Usage Example

### Input:
```
We sell wireless gaming keyboards with RGB lighting and 40-hour battery life. 
Our keyboards are compatible with all major gaming platforms including PC, Mac, 
and console gaming systems. We offer a 2-year warranty and customer support via email.
```

### Output:
```
Q1: What is the battery life of your gaming keyboard?
A1: Our wireless gaming keyboards offer an impressive 40-hour battery life on a 
single charge. This means you can enjoy extended gaming sessions without worrying 
about running out of power.

Q2: What gaming platforms does your keyboard support?
A2: Our keyboards are compatible with all major gaming platforms including PC, Mac, 
PlayStation, and Xbox. Simply connect via Bluetooth or the provided 2.4GHz wireless 
adapter for seamless compatibility.

[... Q3-Q8 ...]
```

## 🛠️ Project Structure

```
AI-FAQ GEN/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                   # API configuration (keep secret!)
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── templates/
│   └── index.html        # Web interface
└── static/
    └── style.css         # Styling
```

## 📦 Dependencies

- **Flask** - Web framework
- **google-generativeai** - Google Gemini API client
- **python-dotenv** - Environment variable management

See `requirements.txt` for details.

## 🔑 Environment Variables

```
GEMINI_API_KEY=your_google_gemini_api_key
```

⚠️ **Never commit `.env` file to git!** It's already in `.gitignore`.

## 🎨 Features & Improvements

### Current Capabilities:
- ✅ Input validation (10-5000 characters)
- ✅ Error handling with user-friendly messages
- ✅ Professional FAQ formatting
- ✅ Logging for debugging
- ✅ Copy-to-clipboard functionality
- ✅ Responsive UI design

### Future Enhancements:
- [ ] User authentication
- [ ] FAQ history/save functionality
- [ ] Multiple language support
- [ ] FAQ editing and refinement
- [ ] Analytics dashboard
- [ ] Batch FAQ generation
- [ ] Export to PDF/Word
- [ ] Custom FAQ templates

## 🐛 Troubleshooting

### Error: "GEMINI_API_KEY not found"
→ Check your `.env` file and ensure the API key is set correctly.

### Error: "ModuleNotFoundError: No module named 'google.generativeai'"
→ Run: `pip install -r requirements.txt`

### Error: "API key is invalid or revoked"
→ Check your API key from https://aistudio.google.com/app/apikey

### Flask won't start
→ Make sure you're in the correct directory and all dependencies are installed.

## 📊 API Endpoints

### GET `/` - Main Interface
Returns the FAQ generator web interface.

### POST `/` - Generate FAQs
Generates FAQs from company information.
- Form field: `company_text`
- Response: HTML with generated FAQs

### GET `/api/health` - Health Check
Returns API configuration status.

```json
{
  "status": "ok",
  "api_configured": true
}
```

## 🔒 Security Notes

1. **Never share your `.env` file** - It contains your API key
2. **API Key in `.gitignore`** - Won't be committed to git
3. **Input validation** - Prevents injection attacks
4. **Error messages** - Don't expose sensitive information

## 🎓 Learning Resources

- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)

## 📄 License

Open for personal and educational use.

## 💡 Tips for Better FAQs

1. **Detailed Input** - Provide comprehensive company/product information
2. **Specific Domain** - The more specific, the better the FAQs
3. **Business Details** - Include pricing, support, and features
4. **Example Usage** - Mention how your product/service is used

## 📞 Support

For issues with:
- **Google API** - Check: https://ai.google.dev/docs
- **Flask** - Check: https://flask.palletsprojects.com/
- **Python** - Check: https://docs.python.org/

---

**Built with ❤️ using Google Gemini AI and Flask**
