# Gemini-AI-Multi-Application-Suite

A comprehensive collection of Streamlit applications showcasing the capabilities of Google's Gemini 2.5 Flash AI model. This project demonstrates four different implementations: simple Q&A, conversational chat with streaming, session-based chat history, and image analysis.

## 🌟 Features

### 1. **Simple Q&A Chatbot** (`app.py`)
- Basic question-and-answer interface
- Instant AI-generated responses
- Clean and simple UI

### 2. **Chat with Streaming** (`chat.py`)
- Real-time streaming responses
- Maintains conversation context
- See AI responses as they're generated
- View complete chat history

### 3. **Q&A with Session History** (`qachat.py`)
- Persistent chat history using session state
- Multiple conversations in one session
- User-friendly formatted chat display
- Perfect for extended conversations

### 4. **Image Analysis** (`vision.py`)
- Upload and analyze images (JPG, JPEG, PNG)
- Ask questions about uploaded images
- Get AI-generated descriptions and insights
- Multimodal AI capabilities

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key ([Get it here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/End-To-End-Gemini-Project.git
   cd End-To-End-Gemini-Project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**
   - Create a `.env` file in the project root
   - Add your Google API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

### Running the Applications

**Simple Q&A:**
```bash
streamlit run app.py
```

**Chat with Streaming:**
```bash
streamlit run chat.py
```

**Q&A with Session History:**
```bash
streamlit run qachat.py
```

**Image Analysis:**
```bash
streamlit run vision.py
```

Each application will open in your browser at `http://localhost:8502`

## 📦 Dependencies

- `streamlit` - Web framework for interactive apps
- `google-generativeai` - Google's Gemini AI SDK
- `python-dotenv` - Environment variable management
- `Pillow` - Image processing for vision features

## 🔧 Technologies Used

- **Google Gemini 2.5 Flash** - Latest AI model with multimodal capabilities
- **Streamlit** - Fast web app framework for data science
- **Python 3.14** - Modern Python features

## 📝 Project Structure

```
End-To-End-Gemini-Project/
├── app.py              # Simple Q&A chatbot
├── chat.py             # Streaming chat with history
├── qachat.py           # Session-based Q&A with history
├── vision.py           # Image analysis application
├── requirements.txt    # Project dependencies
├── .env               # API key configuration (create this)
├── .gitignore         # Git ignore rules
├── LICENSE            # Project license
└── README.md          # This file
```

## 🎯 Use Cases

- **Learning Tool**: Understand different Streamlit and AI implementation patterns
- **Prototype Base**: Use as a starting point for your own AI applications
- **AI Experimentation**: Test different prompts and conversation styles
- **Image Analysis**: Get insights from images using AI vision capabilities

## 🔒 Security Notes

- Never commit your `.env` file or API keys to version control
- Keep your API key confidential
- The `.gitignore` file is configured to exclude sensitive files

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Rishikesh Mishra**

## 🙏 Acknowledgments

- Google for the Gemini AI API
- Streamlit for the amazing web framework
- The open-source community

## 📧 Contact

For questions or feedback, please open an issue in the repository.

---

**⭐ If you find this project helpful, please give it a star!**
