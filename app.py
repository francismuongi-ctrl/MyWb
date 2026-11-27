from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # Needed for flash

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

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html", profile=PROFILE, projects=PROJECTS)

@app.route("/blogs")
def blogs():
    return render_template("blogs.html", profile=PROFILE, posts=BLOG_POSTS)

@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        # Print to terminal for testing (or connect Flask-Mail / Formspree here)
        print(f"New message from {name} ({email}) - {subject}: {message}")

        flash('Message sent! Thank you for reaching out.')
        return redirect(url_for('contacts'))

    return render_template('contacts.html')

if __name__ == "__main__":
    app.run(debug=True)

