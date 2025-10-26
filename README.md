# 🎬 Internboot – Movie Recommendation System  

A **Movie Recommendation System** built using **HTML, CSS, JavaScript, Python (Pandas, NumPy, Scikit-learn, Surprise)** with a **SQLite / PostgreSQL** database.  
It recommends movies based on user preferences using **content-based** and **collaborative filtering** techniques, trained on a **Kaggle movie dataset**.  

---

## 🚀 Overview  
Internboot predicts and displays movies a user might enjoy by analyzing both movie metadata and user behavior.  
It’s a full-stack data science + web development project combining interactive frontend with machine-learning models.

---

## 🧠 Tech Stack  
**Frontend:** HTML, CSS, JavaScript  
**Backend & ML:** Python, Pandas, NumPy, Scikit-learn, Surprise  
**Database:** SQLite / PostgreSQL  
**Dataset:** MovieLens / TMDB dataset from Kaggle  

---

## ⚙️ Features  
- 🎥 **Content-Based Filtering:** Recommends movies with similar genres, keywords, and cast.  
- 👥 **Collaborative Filtering:** Uses Surprise library (SVD/KNNBaseline) to predict unseen ratings.  
- 💾 **Database Integration:** Stores movie info and user ratings.  
- 💡 **Responsive Web Interface:** Built using HTML, CSS, and JavaScript.  
- 📊 **Data Preprocessing:** Cleans and structures dataset using Pandas and NumPy.  

---

## 🛠️ Setup & Installation  
```bash
# 1. Clone the repository
git clone https://github.com/VaibhavDwivedi-tx/Internboot.git
cd Internboot

# 2. Install dependencies
pip install pandas numpy scikit-learn surprise sqlalchemy

# 3. (Optional) Initialize database
python setup_db.py

# 4. Run the backend
python app.py
Then open index.html in your browser to use the web interface.

🧩 How It Works
Loads and cleans Kaggle dataset using Pandas.

Extracts features from genres, keywords, and cast.

Trains machine learning models using Scikit-learn and Surprise.

Generates personalized recommendations for users.

Displays results dynamically on the frontend.

📁 Project Structure
csharp
Copy code
Internboot/
├── data/            # Dataset files
├── models/          # Trained models / serialized data
├── static/          # JS, CSS, images
├── templates/       # HTML files
├── app.py           # Main backend script
├── requirements.txt
└── README.md
🧾 Dataset Sources
MovieLens 100K Dataset

TMDB 5000 Movie Dataset

🧭 Future Enhancements
User authentication and session management

Real-time data from TMDB API

Improved hybrid model accuracy

Deployment via Flask + Render / Heroku

👤 Author
Vaibhav Dwivedi
