import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session  # type: ignore

app = Flask(__name__)

app.secret_key = os.environ.get('SECRET_KEY', 'mylokosecretkii!')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'local-dev-password')

# database connection and initialization
def init_db():
    conn = sqlite3.connect('blog.db')
    c = conn.cursor()
    c.execute('''

        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            summary TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()
from flask import Flask, render_template, request, flash, redirect, url_for  # type: ignore

app = Flask(__name__)
app.secret_key = "mylokosecretkii!"

PROFILE = {
    "name": "Francis Muongi",
    "role": "Data Analyst, machine learning enthusiast and Networking Admin",
    "bio": "I build data-driven applications, machine learning models, and web tools using Python.",
    "github": "https://github.com/francismuongi-ctrl",
    "email": "francismuongi@gmail.com"
}

PROJECTS = [
    {
        "title": "Data Analysis Pipeline",
        "description": "Exploratory data analysis and visualization using Pandas and Matplotlib.",
        "tech": "Python, Pandas, Scikit-Learn",
        "repo_url": "https://github.com/francismuongi-ctrl/data-analysis-pipeline"
    },
    {
        "title": "Personal Portfolio Website",
        "description": "Responsive web application built from scratch using Flask and Jinja2.",
        "tech": "Python, Flask, HTML/CSS",
        "repo_url": "https://github.com/francismuongi-ctrl/personal-portfolio-website"
    }
]

BLOG_POSTS = [
    {
        "title": "Getting Started with Flask",
        "date": "November 23, 2026",
        "summary": "How to structure a clean Python web application using Jinja2 template inheritance.",
        "content": "Full article content goes here..."
    },
    {
        "title": "Data Cleaning Tips in Pandas",
        "date": "November 18, 2026",
        "summary": "Essential techniques for handling missing values and formatting datasets.",
        "content": "Full article content goes here..."
    }
]

@app.route("/")
def home():
    return render_template("index.html", profile=PROFILE)

@app.route("/about")
def about():
    return render_template("about.html", profile=PROFILE)

@app.route('/portfolio')
def portfolio():
    projects = [
        {
            "title": "Kenya AI Adoption Data Analysis (2022–2026)",
            "description": "Data analysis project tracking generative AI user growth, tool rankings, and use-case trends in Kenya using Python, pandas, and matplotlib.",
            "tech": ["Python", "Pandas", "Matplotlib", "Data Analysis"],
            "github_url": "https://github.com/francismuongi-ctrl/kenya-ai-adoption-data-analysis",
            "image": "images/kenya_ai_chart.png"  
        }
        
    ]
    return render_template('portfolio.html', projects=projects)



@app.route('/blogs')
def blogs():
    conn = sqlite3.connect('blog.db')
    conn.row_factory = sqlite3.Row
    articles = conn.execute('SELECT * FROM articles ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('blogs.html', articles=articles)


@app.route('/article/<int:article_id>')
def read_article(article_id):
    conn = sqlite3.connect('blog.db')
    conn.row_factory = sqlite3.Row
    article = conn.execute('SELECT * FROM articles WHERE id = ?', (article_id,)).fetchone()
    conn.close()
    return render_template('article.html', article=article)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if request.form.get('password') == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('write'))
        else:
            error = 'Incorrect password.'
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('blogs'))

@app.route('/write', methods=['GET', 'POST'])
def write():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        # Save to SQLite database here
        return redirect(url_for('blogs'))
        
    return render_template('write.html')

@app.route('/write', methods=['GET', 'POST'])
def write_article():
    if request.method == 'POST':
        if request.form['password'] != ADMIN_PASSWORD:
            return "Wrong password!", 403
            
        title = request.form['title']
        summary = request.form['summary']
        content = request.form['content']

        conn = sqlite3.connect('blog.db')
        conn.execute('INSERT INTO articles (title, summary, content) VALUES (?, ?, ?)',
                     (title, summary, content))
        conn.commit()
        conn.close()
        return redirect(url_for('blogs'))

    return render_template('write.html')

@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        # terminal testing
        print(f"New message from {name} ({email}) - {subject}: {message}")

        flash('Message sent! Thank you for reaching out.')
        return redirect(url_for('contacts'))

    return render_template('contacts.html')

if __name__ == "__main__":
    app.run(debug=True)

