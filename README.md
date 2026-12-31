# AI DevOps Agent

A powerful AI-powered DevOps assistant that combines a modern Next.js frontend with a Python backend to help streamline development and operations tasks.

## 🌟 Features

- **Modern Web Interface**: Built with Next.js 13+ using the App Router
- **Python Backend**: Robust backend service built with FastAPI/Python
- **AI Integration**: Advanced AI capabilities for DevOps automation
- **Real-time Updates**: Instant feedback and updates for system operations
- **Cross-platform Support**: Works across different operating systems and environments

## 🛠️ Tech Stack

### Frontend
- Next.js 13+
- React
- TailwindCSS
- ESLint for code quality

### Backend
- Python
- FastAPI
- AI/ML libraries

## 🚀 Getting Started

### Prerequisites
- Node.js 18+ for frontend
- Python 3.10+ for backend
- npm or yarn package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/adity982/AI-DEVOPS-AGENT.git
cd AI-DEVOPS-AGENT
```

2. Set up the frontend:
```bash
cd frontend
npm install
```

3. Set up the backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then set GOOGLE_API_KEY
```

### Running the Application

1. Start the backend server:
```bash
cd backend
uvicorn main:app --reload --port 8000
```

2. In a new terminal, start the frontend development server:
```bash
cd frontend
npm run dev
```

The application will be available at [http://localhost:3000](http://localhost:3000)

## 🔧 Configuration

- **Frontend:** set `NEXT_PUBLIC_API_URL` (for example `http://localhost:8000`) in `frontend/.env.local`.
- **Backend:** `GOOGLE_API_KEY` is required; `GEMINI_MODEL` is optional and defaults to `gemini-2.5-flash` (`gemini-1.5-flash` has been retired).

## 🧪 Tests

```bash
cd backend
pip install -r requirements-dev.txt
pytest -q
```

The tests stub the Gemini call, so they need no API key or network. CI runs them on every push and pull request.

## 📝 API Documentation

The backend API documentation is automatically generated and can be accessed at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details

## 👥 Authors

- **adity982** - *Initial work*

## 🙏 Acknowledgments

- Thanks to all contributors who participate in this project
- Next.js team for the amazing framework
- Python community for excellent tools and libraries
