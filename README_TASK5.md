# 🎨 Multi-Modal AI Assistant - Task 5

**A completely offline multi-modal AI assistant built with Streamlit, Ollama, and Tesseract OCR.**

![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.58.0-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Requirements](#requirements)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

**Multi-Modal AI Assistant** is a complete offline solution for image analysis, text extraction, and intelligent conversation using local AI models. Built for the **Elevance Skill Technologies Internship - Week 4-5**.

### Key Highlights:
- ✅ **Completely Offline** - Works without internet after initial setup
- ✅ **Local AI Models** - Uses Ollama + qwen3 for privacy
- ✅ **Full-Featured UI** - 4 tabs with professional layout
- ✅ **Image Analysis** - Q&A with image understanding
- ✅ **Text Extraction** - OCR using Tesseract
- ✅ **Conversation Memory** - Complete history tracking
- ✅ **Export Options** - Save conversations as JSON
- ✅ **GitHub Ready** - Clone and run immediately

---

## ✨ Features

### 📤 Upload Tab
- Drag & drop image upload (single/multiple)
- Image preview with metadata (size, format, date)
- Delete uploaded images
- Quick "Analyze" button to jump to Analysis tab

### 🔍 Analysis Tab (Side-by-Side Layout)
**Left Side (45%):**
- Image display with zoom controls (50-200%)
- Extract text from image (Tesseract OCR)
- View extracted text in expandable area

**Right Side (55%):**
- Conversation history with all Q&A pairs
- Ask question input area
- Send button for analysis
- 5 suggested questions (auto-generated)

### 📚 History Tab
- Timeline view of all conversations
- Expandable sessions per image
- Individual conversation display
- Export session as JSON
- Delete individual sessions
- Export all conversations
- Clear all history button

### ⚙️ Settings Tab
**Image Processing:**
- Image quality (Low/Medium/High)
- Auto-enhance toggle
- Text extraction toggle

**AI Model:**
- Current model display (qwen3 - Ollama)
- Analysis depth selector
- Response language choice

**Privacy & Data:**
- Delete all conversations
- Privacy toggles
- Complete local data storage info

**Display:**
- Theme selector (Light/Dark)
- Export format selector

### 🔄 Comparison Mode
- Select 2+ images
- Side-by-side comparison view
- AI-powered comparison analysis
- Similarities & differences highlighted

### 🛠️ Sidebar Tools
- **Image Editing** - Ready for crop, rotate, enhance
- **Comparison Mode** - Easy access button
- **Ollama Status** - Real-time connection check

---

## 💻 Installation

### Prerequisites
```bash
# Required:
- Python 3.8 or higher
- Ollama (https://ollama.ai)
- Git

# System Requirements:
- 2GB+ RAM
- 1GB+ Disk space (for models)
- Windows/Mac/Linux
```

### Step 1: Clone Repository
```bash
git clone https://github.com/NikhilSatya34/multimodal-ai-assistant.git
cd multimodal-ai-assistant
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Install Tesseract OCR

**Windows:**
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to: `C:\Program Files\Tesseract-OCR`
3. In code (line ~180), uncomment:
   ```python
   pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
   ```

**Mac:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Step 5: Install & Setup Ollama
```bash
# Download from https://ollama.ai
# Install and run:

ollama serve

# In a NEW terminal, pull the qwen3 model:
ollama pull qwen3

# Keep "ollama serve" running in background
```

### Step 6: Run Application
```bash
streamlit run multimodal_ai_assistant.py
```

The app will open at `http://localhost:8501`

---

## 🚀 Setup Instructions (Detailed)

### Complete Setup Flow

```
1. CLONE REPO
   git clone <url>
   cd multimodal-ai-assistant

2. VIRTUAL ENV
   python -m venv venv
   venv\Scripts\activate

3. INSTALL REQUIREMENTS
   pip install -r requirements.txt

4. INSTALL TESSERACT
   Windows: Download + Install from link
   Mac: brew install tesseract
   Linux: sudo apt-get install tesseract-ocr

5. SETUP OLLAMA
   Download from https://ollama.ai
   Install on your machine

6. RUN OLLAMA SERVER (Keep this running!)
   Terminal 1: ollama serve

7. PULL QWEN3 MODEL
   Terminal 2: ollama pull qwen3
   (Takes 2-3 minutes, ~4GB)

8. RUN APP
   Terminal 2: streamlit run multimodal_ai_assistant.py

9. OPEN BROWSER
   http://localhost:8501
```

---

## 📖 Usage Guide

### Basic Workflow

```
1. UPLOAD IMAGES
   └─ Go to "Upload" tab
   └─ Drag & drop images or click
   └─ See uploaded images with details

2. ANALYZE IMAGE
   └─ Go to "Analysis" tab
   └─ Select image from dropdown
   └─ See image on left, chat on right

3. ASK QUESTIONS
   └─ Type question in right panel
   └─ Click "Send Question"
   └─ Get AI analysis from qwen3
   └─ View in conversation history

4. EXTRACT TEXT
   └─ Click "Extract Text from Image"
   └─ View OCR results below image
   └─ Copy text for use elsewhere

5. VIEW HISTORY
   └─ Go to "History" tab
   └─ See all conversations
   └─ Export as JSON
   └─ Delete old sessions

6. COMPARE IMAGES
   └─ Upload 2+ images
   └─ Click "Compare Images" in sidebar
   └─ Select 2 images
   └─ See side-by-side analysis
```

### Advanced Features

**Suggested Questions:**
- 5 auto-generated questions appear in Analysis tab
- Click any to get instant analysis

**Settings Customization:**
- Adjust image quality
- Control text extraction
- Set analysis depth
- Choose response language

**Data Export:**
- Export individual conversations as JSON
- Export all conversations together
- Download for offline backup

---

## 📁 Project Structure

```
multimodal-ai-assistant/
│
├── multimodal_ai_assistant.py      # Main Streamlit app
├── requirements.txt                # Python dependencies
├── .env                           # API keys (not in repo)
├── README.md                      # This file
│
├── docs/
│   ├── SETUP.md                  # Detailed setup guide
│   ├── USAGE.md                  # How to use guide
│   └── TROUBLESHOOTING.md        # Common issues & fixes
│
├── models/
│   └── (Ollama models download here locally)
│
└── exports/
    └── (User exports saved here)
```

---

## 🛠️ Technologies Used

| Technology | Purpose | Version |
|-----------|---------|---------|
| **Streamlit** | Web UI framework | 1.58.0 |
| **Python** | Programming language | 3.8+ |
| **Ollama** | Local AI models | Latest |
| **qwen3** | LLM for image analysis | Latest |
| **Tesseract** | OCR for text extraction | 5.0+ |
| **Pillow** | Image processing | 10.0+ |
| **requests** | HTTP requests | 2.31.0 |

---

## 📦 Requirements

### Python Packages
```
streamlit==1.58.0
pillow==10.0.0
requests==2.31.0
python-dotenv==1.0.0
pytesseract==0.3.10
```

### System Software
```
Python 3.8+
Ollama (any version)
Tesseract OCR 5.0+
```

### Disk Space
```
Python + libraries: 500MB
Ollama: 1GB
qwen3 model: ~4GB
Total: ~5.5GB
```

### RAM Requirements
```
Minimum: 2GB
Recommended: 4GB+
For smooth operation: 8GB+
```

---

## 🔧 Troubleshooting

### Issue: "Ollama not running"
```
❌ Error: Can't connect to Ollama

Solution:
1. Open terminal
2. Run: ollama serve
3. Keep it running
4. Refresh Streamlit app
```

### Issue: "qwen3 model not found"
```
❌ Error: Model not available

Solution:
1. Open new terminal (keep ollama serve running)
2. Run: ollama pull qwen3
3. Wait for download (5-10 minutes)
4. Try again
```

### Issue: "Tesseract not installed"
```
❌ Error: pytesseract not found

Solution:
Windows:
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Install normally
- Uncomment line in code (see Setup)

Mac:
- Run: brew install tesseract

Linux:
- Run: sudo apt-get install tesseract-ocr
```

### Issue: "Port 8501 already in use"
```
❌ Error: Address already in use

Solution:
# Find what's using port
lsof -i :8501

# Kill the process
kill -9 <PID>

# Or use different port
streamlit run app.py --server.port 8502
```

### Issue: "ImportError: No module named 'streamlit'"
```
❌ Error: Dependencies not installed

Solution:
pip install -r requirements.txt

# Or manually install
pip install streamlit pillow requests python-dotenv pytesseract
```

### Issue: App is slow
```
❌ Problem: Taking too long to respond

Causes & Solutions:
1. First request loads model (takes 30-60 seconds) - NORMAL
2. Not enough RAM - Close other apps
3. Ollama struggling - Restart ollama serve
4. Network issue - Not applicable (fully offline)
```

---

## 💡 Tips & Best Practices

### Performance Tips
- Keep Ollama server running in background
- First question will be slower (model loading) - NORMAL
- Subsequent questions are faster
- Use "High" image quality for better analysis

### Privacy Tips
- All data stored locally - no cloud uploads
- All conversations saved locally
- Export conversations for backup
- Delete old sessions to save disk space

### Image Tips
- Clear images work best (high resolution)
- Text extraction works with clear text
- Suggested questions adapt to image content
- Zoom feature helps with details

---

## 📝 Example Usage

### Example 1: Analyze an ID Card
```
1. Upload image of ID card
2. Go to Analysis tab
3. Click "Extract Text from Image"
4. OCR extracts all visible text
5. Ask: "What information is visible on this ID?"
6. qwen3 analyzes and responds
7. Export conversation as JSON
```

### Example 2: Compare Two Images
```
1. Upload 2 product images
2. Click "Compare Images" in sidebar
3. Select both images
4. Get comparison analysis
5. See similarities & differences
6. Save conversation for reference
```

### Example 3: Document Analysis
```
1. Upload document screenshot
2. Extract text with OCR
3. Ask questions about content
4. Get summaries and analysis
5. Export results
6. Use for research/work
```

---

## 🚀 Deployment

### Local System
```bash
streamlit run multimodal_ai_assistant.py
```

### Server Deployment
```bash
# For production use
streamlit run multimodal_ai_assistant.py \
  --server.port 8501 \
  --server.headless true
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "multimodal_ai_assistant.py"]
```

---

## 🤝 Contributing

### How to Contribute

1. **Fork the repository**
```bash
git clone https://github.com/YOUR_USERNAME/multimodal-ai-assistant.git
```

2. **Create feature branch**
```bash
git checkout -b feature/your-feature-name
```

3. **Make changes**
```bash
# Edit files
# Test thoroughly
```

4. **Commit & push**
```bash
git add .
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
```

5. **Create Pull Request**
- Go to GitHub
- Click "New Pull Request"
- Describe your changes
- Submit!

### Areas to Contribute
- [ ] Image editing tools (crop, rotate, enhance)
- [ ] Additional OCR languages
- [ ] More Ollama model options
- [ ] Enhanced comparison features
- [ ] Database integration
- [ ] API endpoint creation
- [ ] Mobile app version
- [ ] Documentation improvements

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

### Attribution
- **Project:** Multi-Modal AI Assistant - Task 5
- **Author:** Nikhil Satya (NikhilSatya34)
- **Organization:** Elevance Skill Technologies
- **Internship:** Week 4-5 Project

---

## 🙏 Acknowledgments

- **Streamlit** - For amazing web framework
- **Ollama** - For making local AI accessible
- **Tesseract** - For OCR capabilities
- **qwen3** - For powerful language model
- **Elevance Skill Technologies** - For internship opportunity

---

## 📞 Support

### Getting Help

1. **Check Troubleshooting Section** - Common issues & solutions
2. **Read Documentation** - Check docs/ folder
3. **GitHub Issues** - Report bugs or ask questions
4. **Email** - b.nikhilsatya.dev@gmail.com

### Common Questions

**Q: Do I need internet?**
A: No! Completely offline after setup. No API keys needed.

**Q: Can I use different models?**
A: Yes! Change OLLAMA_MODEL in code (line 17)

**Q: How much disk space?**
A: ~5.5GB total (Python + Ollama + models)

**Q: Can I share this on GitHub?**
A: Yes! It's MIT licensed. Just credit the original author.

**Q: How fast is it?**
A: First request ~30-60s (model load), subsequent ~5-10s each

**Q: Can others fork and run?**
A: Yes! Just follow README setup steps

---

## 🎓 Learning Resources

### Helpful Links
- [Streamlit Docs](https://docs.streamlit.io)
- [Ollama Official](https://ollama.ai)
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki)
- [Python 3.8+](https://python.org)

### Related Projects
- Task 1: Sentiment Analysis Chatbot
- Task 2: Medical Q&A Chatbot
- Task 3: Dynamic Knowledge Base
- Task 4: arXiv Expert Chatbot
- Task 5: **Multi-Modal AI Assistant** ← You are here
- Task 6: Multilingual Chatbot

---

## 📊 Project Stats

```
Lines of Code: ~950
Functions: 15
UI Components: 50+
Features: 20+
Supported Models: 6+
Languages: 3+
```

---

## ⭐ Star This Project!

If you found this useful, please give it a star! ⭐

```bash
# Don't forget to star on GitHub! 🌟
```

---

## 🚀 What's Next?

### Future Enhancements
- [ ] Real-time image captioning
- [ ] Advanced image editing tools
- [ ] Database storage for conversations
- [ ] API endpoints
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Custom model training
- [ ] Performance optimization

### Roadmap
- v1.1 - Image editing tools
- v1.2 - Database integration
- v1.3 - API creation
- v1.4 - Mobile app

---

## 📅 Last Updated

**Date:** June 18, 2026
**Version:** 1.0.0
**Status:** ✅ Complete & Working

---

## 🎯 Quick Start (TL;DR)

```bash
# 1. Clone
git clone <url>
cd multimodal-ai-assistant

# 2. Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 3. Tesseract (Windows)
# Download & install from: https://github.com/UB-Mannheim/tesseract/wiki

# 4. Ollama (Keep running!)
ollama serve

# 5. Model (New terminal)
ollama pull qwen3

# 6. Run (New terminal)
streamlit run multimodal_ai_assistant.py

# 7. Open browser
# http://localhost:8501
```

---

## 👤 Author

**Nikhil Satya**
- GitHub: [@NikhilSatya34](https://github.com/NikhilSatya34)
- Email: b.nikhilsatya.dev@gmail.com
- Intern ID: VMMhP2
- Organization: Elevance Skill Technologies

---

## 🎉 Thank You!

Thank you for using Multi-Modal AI Assistant! If you have questions, suggestions, or improvements, feel free to open an issue or pull request.

**Happy analyzing! 🚀**

---

*Last updated: June 18, 2026*
