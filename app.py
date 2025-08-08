from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)

# Load feedbacks
def load_feedbacks():
    try:
        with open("feedback.json", "r") as f:
            return json.load(f)
    except:
        return []

# Save feedbacks
def save_feedback(feedback):
    data = load_feedbacks()
    data.append(feedback)
    with open("feedback.json", "w") as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    feedback = {'name': name, 'email': email, 'message': message}
    save_feedback(feedback)
    return redirect('/thanks')

@app.route('/thanks')
def thanks():
    return "<h2>Thank you for your feedback!</h2><a href='/'>Go Back</a>"

@app.route('/admin')
def admin():
    feedbacks = load_feedbacks()
    return render_template('feedbacks.html', feedbacks=feedbacks)

if __name__ == '__main__':
    app.run(debug=True)
