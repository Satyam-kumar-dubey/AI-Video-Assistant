# 🎥 AI Video Assistant

An AI-powered video and meeting assistant that transforms long videos and audio recordings into meaningful, structured insights. It automatically transcribes content, generates concise summaries, extracts action items and key decisions, and lets you interact with the content through an AI-powered conversational interface.

Built using **Python, LangChain, Groq, Whisper, Sarvam AI, and Retrieval-Augmented Generation (RAG).**

---

## ✨ Features

- **YouTube Video Processing:** Extract audio directly from YouTube videos using `yt-dlp`.
- **Local Audio/Video Support:** Process locally stored audio and video files.
- **Intelligent Transcription:** Convert speech into text using OpenAI Whisper.
- **Multilingual Support:** Supports English transcription through Whisper and Hinglish transcription with English translation through Sarvam AI.
- **AI-Powered Summarization:** Generate concise and structured summaries of lengthy transcripts.
- **Automatic Title Generation:** Generate meaningful titles based on video or meeting content.
- **Action Item Extraction:** Identify tasks, responsible individuals, and deadlines.
- **Key Decision Extraction:** Automatically identify important decisions discussed in the recording.
- **Open Question Detection:** Extract unresolved questions and topics requiring follow-up.
- **Conversational AI (RAG):** Ask questions about the processed video and receive context-aware answers based on its transcript.
- **Semantic Search:** Retrieve relevant transcript segments using vector embeddings and ChromaDB.

---

## 🏗️ Architecture

The application follows a modular processing pipeline:

```text
          YouTube URL / Local File
                    |
                    v
             Audio Processor
                    |
        Download / Convert to WAV
                    |
                    v
               Audio Chunking
                    |
                    v
              Transcription
              /           \
         English         Hinglish
            |                |
          Whisper         Sarvam AI
              \           /
                    |
                    v
              Full Transcript
                    |
          +---------+----------+
          |         |          |
          v         v          v
       Summary   Extraction   Title
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Actions  Decisions  Questions
                    |
                    v
              RAG Pipeline
                    |
             Text Chunking
                    |
             Embeddings
                    |
                ChromaDB
                    |
               Retriever
                    |
              Groq LLM
                    |
                    v
             Question Answering
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM orchestration and RAG pipeline |
| Groq | LLM inference |
| GPT-OSS 120B | Language model used through Groq |
| OpenAI Whisper | Local speech-to-text transcription |
| Sarvam AI | Hinglish speech transcription and translation |
| yt-dlp | YouTube audio extraction |
| PyDub | Audio conversion and processing |
| FFmpeg | Audio/video processing |
| ChromaDB | Vector database |
| HuggingFace Embeddings | Semantic text embeddings |
| Sentence Transformers | Embedding model support |

---

## 📂 Project Structure

```text
AI-Video-Assistant/
│
├── core/
│   ├── llm.py              # Groq LLM configuration
│   ├── transcriber.py      # Whisper and Sarvam transcription
│   ├── summarizer.py       # Summary and title generation
│   ├── extractor.py        # Action items, decisions and questions
│   ├── rag_engine.py       # Retrieval-Augmented Generation
│   └── vector_store.py     # ChromaDB and embeddings
│
├── utils/
│   └── audio_processor.py  # Downloading, conversion and chunking
│
├── main.py                 # Application entry point
├── Requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Satyam-kumar-dubey/AI-Video-Assistant.git

cd AI-Video-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r Requirements.txt
```

### 4. Install FFmpeg

FFmpeg is required for audio extraction and conversion.

**macOS**

```bash
brew install ffmpeg
```

**Ubuntu / Debian**

```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows**

Download FFmpeg from:

https://ffmpeg.org/download.html

Ensure FFmpeg is accessible through your system PATH.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key

SARVAM_API_KEY=your_sarvam_api_key

WHISPER_MODEL=small

SARVAM_STT_MODEL=saaras:v2.5
```

**API Keys:**

- Groq: https://console.groq.com/keys
- Sarvam AI: https://dashboard.sarvam.ai/

Groq is required for AI summarization, extraction, and question answering.

Sarvam AI is required for Hinglish transcription. English transcription uses the locally running Whisper model.

**Important:** Never commit your `.env` file or expose your API keys publicly.

---

## 🚀 Usage

Start the application:

```bash
python main.py
```

### Step 1: Provide an input source

Enter a YouTube URL or the path to a local audio/video file.

Example:

```text
Enter YouTube URL or local file path:
https://www.youtube.com/watch?v=VIDEO_ID
```

For a local file:

```text
Enter YouTube URL or local file path:
./recordings/meeting.mp4
```

### Step 2: Select transcription language

```text
Language (english/hinglish): english
```

Available options:

- `english` – Uses OpenAI Whisper for local transcription.
- `hinglish` – Uses Sarvam AI to transcribe and translate speech into English.

### Step 3: Get AI-generated insights

The assistant generates:

- Video or meeting title
- Complete transcript
- AI-generated summary
- Action items
- Key decisions
- Open questions

### Step 4: Interact with your content

After processing, enter the conversational interface.

Example:

```text
💬 Chat with your meeting (type 'exit' to quit)

You: What were the main decisions discussed?

Assistant: [AI-generated answer based on the transcript]

You: What tasks were assigned?

Assistant: [AI-generated answer based on the transcript]

You: exit
```

---

## 🧠 How RAG Works

The project uses Retrieval-Augmented Generation (RAG) to enable contextual conversations with processed video content.

The workflow consists of:

1. **Transcript Processing:** The complete transcript is divided into smaller text chunks.
2. **Embedding Generation:** HuggingFace's `all-MiniLM-L6-v2` model converts text chunks into vector embeddings.
3. **Vector Storage:** Embeddings are stored in ChromaDB.
4. **Semantic Retrieval:** When a user asks a question, the retriever finds the four most relevant transcript chunks.
5. **Contextual Answer Generation:** Groq's GPT-OSS 120B model generates an answer using the retrieved context.

The assistant is instructed to answer using the transcript context and indicate when the requested information cannot be found.

---

## 🔑 Environment Configuration

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key for Groq LLM inference |
| `SARVAM_API_KEY` | API key for Sarvam speech-to-text translation |
| `WHISPER_MODEL` | Whisper model size (default: `small`) |
| `SARVAM_STT_MODEL` | Sarvam transcription model (default: `saaras:v2.5`) |

---

## 🔮 Future Improvements

- [ ] Interactive Streamlit dashboard.
- [ ] Support for additional languages.
- [ ] Speaker identification and diarization.
- [ ] Timestamp-based transcript navigation.
- [ ] Export summaries and meeting insights as PDF.
- [ ] Persistent conversation history.
- [ ] Improved document and transcript management.
- [ ] Cloud deployment and API integration.

---

## 🤝 Contributing

Contributions, suggestions, and feature requests are welcome!

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 👨‍💻 Author

**Satyam Kumar Dubey**

- GitHub: https://github.com/Satyam-kumar-dubey

---

## ⭐ Support

If you find this project useful, consider giving the repository a star!

Your support and feedback are appreciated.

---

*Built with Python, LangChain, and Generative AI.*
