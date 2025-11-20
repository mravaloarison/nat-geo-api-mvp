# Discover Nature - Python API

> **From Digital Distraction to Ecological Discovery**

[![Project Proposal](https://img.shields.io/badge/View-Project_Proposal-3fa66e?style=for-the-badge)](https://mravaloarison.github.io/discover-nature-proposal/)
[![iOS App](https://img.shields.io/badge/iOS-Swift_App-2D8659?style=for-the-badge&logo=apple)](https://github.com/mravaloarison/nat-geo-ios-mvp)

A Flask-based REST API powering the Discover Nature mobile application. This backend service provides AI-generated educational content, wildlife quizzes, and curated science news to help users explore and understand local biodiversity.

---

## Overview

Discover Nature transforms smartphones from distractions into tools for ecological discovery. This API serves as the intelligent backend that:

- **Generates personalized wildlife fun facts** using Google's Gemini AI
- **Creates adaptive daily quizzes** tailored to user knowledge
- **Curates science news** from multiple sources including National Geographic
- **Integrates with biodiversity databases** (iNaturalist, GBIF) for real-time data

This project is part of a **National Geographic Level I Grant Proposal** aimed at addressing the growing disconnect between digital-native generations and the natural world.

---

## Features

### Core Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check - returns welcome message |
| `/ping` | GET | Simple connectivity test |
| `/fun-facts` | GET | AI-generated fascinating species facts |
| `/generate_quizz_route` | GET | Personalized wildlife knowledge quizzes |
| `/science_news` | GET | Latest environmental science news |
| `/nat_geo` | GET | Curated National Geographic articles |

### Key Capabilities

- **AI-Powered Content Generation**: Gemini API for dynamic, never-stale educational content
- **Real-Time News Aggregation**: Pulls from NewsAPI and National Geographic RSS feeds
- **Error Handling**: Robust error responses for reliability
- **Scalable Architecture**: Designed to support 100-200 beta users initially

---

## 🛠️ Tech Stack

- **Framework**: Flask (Python 3.x)
- **AI/ML**: Google Gemini API
- **News Sources**: NewsAPI, Nasa API
- **Deployment**: Firebase/Cloud hosting
- **Client**: iOS (Swift) - [View Repository](https://github.com/mravaloarison/nat-geo-ios-mvp)

---

## 📦 Installation

### Prerequisites

- Python 3.8+
- pip package manager
- API keys for:
  - Google Gemini API
  - NewsAPI (optional)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/mravaloarison/nat-geo-api-mvp.git
   cd nat-geo-api-mvp
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   NEWS_API_KEY=your_news_api_key_here
   FLASK_ENV=development
   ```

5. **Run the application**
   ```bash
   flask run
   ```

The API will be available at `http://localhost:5000`

---

## API Documentation

### Get Fun Facts
```http
GET /fun-facts
```

**Response Example:**
```json
{
  "species": "Monarch Butterfly",
  "fact": "Monarch butterflies migrate up to 3,000 miles...",
  "category": "Insects"
}
```

### Generate Quiz
```http
GET /generate_quizz_route
```

**Response Example:**
```json
{
  "questions": [
    {
      "question": "Which bird can fly backwards?",
      "options": ["Eagle", "Hummingbird", "Sparrow", "Owl"],
      "correct": 1,
      "difficulty": "medium"
    }
  ]
}
```

### Get Science News
```http
GET /science_news
```

**Response Example:**
```json
{
  "articles": [
    {
      "title": "New Species Discovered in Amazon",
      "source": "Science Daily",
      "url": "https://...",
      "publishedAt": "2025-11-20T10:00:00Z"
    }
  ]
}
```

---

## 🗂️ Project Structure

```
nat-geo-api-mvp/
├── app.py                 # Main Flask application
├── utils/
│   ├── gemini_manager.py  # AI content generation
│   ├── news_manager.py    # News aggregation logic
│   └── ...
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

---

## Roadmap

- [x] MVP with core endpoints
- [x] AI-generated fun facts
- [x] Quiz generation system
- [x] News aggregation
- [ ] User authentication
- [ ] Personalized content based on location
- [ ] A/B testing analytics integration
- [ ] Rate limiting and caching
- [ ] Comprehensive API documentation (Swagger/OpenAPI)

---

## Contributing

This project is currently in development as part of a grant proposal. Contributions, suggestions, and feedback are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Author

**Mami Ravaloarison**

- LinkedIn: [@mravaloarison](https://www.linkedin.com/in/mravaloarison)
- GitHub: [@mravaloarison](https://github.com/mravaloarison)

---

## Acknowledgments

- **National Geographic Society** - For the grant opportunity and inspiration
- **iNaturalist & GBIF** - For biodiversity data
- **Google Gemini AI** - For powering intelligent content generation
- Open-source community for excellent tools and libraries

---

## Support

For questions or support regarding this project, please:
- Open an issue on GitHub
- Contact via [LinkedIn](https://www.linkedin.com/in/mravaloarison)