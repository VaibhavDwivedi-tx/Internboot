from flask import Flask, render_template, request, redirect, session, url_for
import pandas as pd

app = Flask(__name__)
app.secret_key = 'YOUR_SECRET_KEY' 


movies = pd.read_csv('movie.csv')

users_db = {} 


GENRES = sorted({genre for genres_str in movies['genres'].dropna() for genre in genres_str.replace('|', ',').split(',')})

@app.route('/')
def root():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if users_db.get(username) == password:
            session['username'] = username
            return redirect(url_for('recommend'))
        else:
            error = "Invalid username or password."
    return render_template('login.html', error=error)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users_db:
            error = "Username already exists."
        else:
            users_db[username] = password
            session['username'] = username
            return redirect(url_for('recommend'))
    return render_template('index.html', error=error) 

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/recommend', methods=['GET', 'POST'])
def recommend():
    if 'username' not in session:
        return redirect(url_for('login'))
    username = session['username']
    recommendations = []
    selected_genre = None
    no_more_movies = False
    if request.method == 'POST':
        selected_genre = request.form.get('genre')
        filtered = movies[movies['genres'].str.contains(selected_genre, case=False, na=False)]
        recommendations = filtered['title'].head(5).tolist()
        no_more_movies = len(filtered) <= 1
    return render_template('recommend.html', username=username, genres=GENRES,
                           recommendations=recommendations,
                           selected_genre=selected_genre,
                           no_more_movies=no_more_movies)

if __name__ == "__main__":
    app.run(debug=True)
