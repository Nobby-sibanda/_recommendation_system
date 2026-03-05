# Udemy Course Recommendation System

A content-based course recommendation engine built with Flask, deployed on Docker. Recommends similar Udemy courses using cosine similarity on course titles, with an analytics dashboard, popularity ratings, KPI metrics, and an in-page AI assistant chatbot.

---

## Features

- **Course Recommendations** — content-based filtering using TF-IDF + cosine similarity across 3,969 courses
- **Popularity Ratings** — each recommendation shows a colour-coded percentile score based on enrolled students
- **KPI Strip** — live metrics: total courses, subjects breakdown, total enrollments, top subject, most popular course
- **Analytics Dashboard** — Chart.js charts for subject distribution, subscriber counts, year/month profit and enrollment trends
- **Chatbot Assistant** — floating in-page assistant that defines terms (Black-Scholes, VaR, NLP, p-value, etc.) across all 11 subjects — fully offline
- **11 Subjects** — Business Finance, Graphic Design, Musical Instruments, Web Development, Quantitative Analysis, Data Science, Machine Learning, Python Programming, Statistics, SQL & Databases, Cybersecurity

---

## Project Structure

```
.
├── app.py                          # Flask app — routes and recommendation logic
├── dashboard.py                    # Dashboard aggregation functions
├── chatbot_kb.py                   # Offline chatbot knowledge base and response engine
├── expand_courses.py               # Script used to expand the catalog with new subjects
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container build instructions
├── templates/
│   ├── index.html                  # Search page (recommendations + KPIs + chatbot)
│   └── dashboard.html              # Analytics dashboard
├── UdemyCleanedTitle.csv           # Course catalog (3,969 courses, 11 subjects)
├── udemy_course_data.csv           # Raw Udemy dataset (used for dashboard metrics)
├── Course Recommendation System.ipynb   # Model prototyping notebook
└── EDA on UdemyDataset.ipynb            # Exploratory data analysis notebook
```

---

## Quick Start

### Prerequisites
- [Docker](https://www.docker.com/get-started) installed and running

### Run with Docker

```bash
# Clone the repository
git clone https://github.com/Nobby-sibanda/_recommendation_system.git
cd _recommendation_system

# Build the image
docker build -t course-recommender .

# Run the container
docker run -d --name course-recommender -p 5001:5000 course-recommender
```

Then open **http://localhost:5001** in your browser.

### Stop the container

```bash
docker stop course-recommender && docker rm course-recommender
```

---

## Usage

### Search Page (`/`)

1. Type a keyword or course title into the search bar (e.g. *"Options Pricing"*, *"Machine Learning"*, *"Guitar"*)
2. Click **Recommend** to see 6 similar courses
3. Each result shows a **popularity bar** — the course's percentile rank by enrolled students:
   - 🟢 ≥75% — Very Popular
   - 🟡 50–74% — Popular
   - 🟠 25–49% — Moderate
   - ⚫ <25% — Niche

### Dashboard (`/dashboard`)

Charts covering:
- Courses by subject
- Subscribers by course level
- Year-wise and month-wise profit
- Year-wise and month-wise subscriber counts

### Chatbot Assistant

Click the **💬** button (bottom-right corner) to open the assistant. Ask questions like:

| Question | Example |
|---|---|
| Define a subject | *"What is Quantitative Analysis?"* |
| Explain a finance term | *"Define Black-Scholes"*, *"What is VaR?"* |
| Explain an ML concept | *"What is overfitting?"*, *"Explain XGBoost"* |
| Statistics terms | *"What is a p-value?"*, *"Explain Bayesian statistics"* |
| Find courses | *"Show me courses on Python"* |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, Flask 3.0 |
| ML | scikit-learn (CountVectorizer + cosine similarity) |
| Data | pandas 2.2, NumPy 1.26 |
| Text cleaning | neattext |
| Server | Gunicorn 21 |
| Frontend | Jinja2 templates, Chart.js 4 (CDN) |
| Container | Docker (python:3.11-slim) |

---

## Subjects Covered

| Subject | Courses |
|---|---|
| Business Finance | 1,199 |
| Web Development | 1,200 |
| Graphic Design | 603 |
| Musical Instruments | 681 |
| Quantitative Analysis | 50 |
| Data Science | 50 |
| Machine Learning | 50 |
| Python Programming | 40 |
| Statistics | 36 |
| SQL & Databases | 30 |
| Cybersecurity | 30 |

---

## How the Recommendation Engine Works

1. Course titles are cleaned (stopwords and special characters removed via `neattext`)
2. Cleaned titles are vectorised using `CountVectorizer` (bag-of-words)
3. A cosine similarity matrix is computed across all courses at startup (precomputed once)
4. For a given query, the engine finds the most similar course titles by cosine score
5. If no exact match exists, a substring search is performed and results are ranked by subscriber count

---

## License

This project is for educational and portfolio purposes.
