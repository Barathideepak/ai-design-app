from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
import random
from ml_models import ml_model

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# MongoDB connection
try:
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    client.server_info()  # Test connection
    db = client['ai_design_db']
    users_collection = db['users']
    feedback_collection = db['feedback']
    print("MongoDB connected successfully")
    
    # Add sample user if not exists
    if not users_collection.find_one({'username': 'admin'}):
        sample_user = {
            'username': 'admin',
            'email': 'admin@example.com',
            'password': generate_password_hash('admin123')
        }
        users_collection.insert_one(sample_user)
        print("Sample user created: admin/admin123")
except Exception as e:
    print(f"MongoDB connection failed: {e}")
    client = None

design_suggestions = [
    {"style": "Modern", "room": "Living Room", "cost": "₹3,50,000", "description": "Clean lines with contemporary furniture"},
    {"style": "Minimalist", "room": "Bedroom", "cost": "₹2,50,000", "description": "Simple, clutter-free space with neutral tones"},
    {"style": "Industrial", "room": "Kitchen", "cost": "₹4,20,000", "description": "Raw materials with exposed brick and metal"},
    {"style": "Bohemian", "room": "Workspace", "cost": "₹1,80,000", "description": "Eclectic mix with vibrant colors and textures"},
    {"style": "Scandinavian", "room": "Bathroom", "cost": "₹2,80,000", "description": "Light woods with cozy, functional design"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        try:
            if client is None:
                flash('Database not connected!', 'error')
                return render_template('login.html')
                
            user = users_collection.find_one({'username': username})
            
            if user and check_password_hash(user['password'], password):
                session['user_id'] = str(user['_id'])
                session['username'] = user['username']
                flash('Login successful!', 'success')
                return redirect(url_for('designs'))
            else:
                flash('Invalid credentials!', 'error')
        except Exception as e:
            flash('Database error!', 'error')
    
    return render_template('login.html')

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    
    try:
        if users_collection.find_one({'$or': [{'username': username}, {'email': email}]}):
            flash('Username or email already exists!', 'error')
        else:
            hashed_password = generate_password_hash(password)
            users_collection.insert_one({
                'username': username,
                'email': email,
                'password': hashed_password
            })
            flash('Account created successfully!', 'success')
            return redirect(url_for('login'))
    except Exception as e:
        flash('Database error!', 'error')
    
    return redirect(url_for('login'))

@app.route('/designs')
def designs():
    return render_template('designs.html')

@app.route('/estimate')
def estimate():
    return render_template('estimate.html')

@app.route('/calculate_estimate', methods=['POST'])
def calculate_estimate():
    room_size = float(request.form['room_size'])
    style = request.form['style']
    
    # Use ML model for cost prediction
    predicted_cost = ml_model.predict_cost(style, room_size)
    
    return jsonify({'estimated_cost': f"₹{predicted_cost:,.0f}"})

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/feedback', methods=['POST'])
def feedback():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    
    try:
        feedback_collection.insert_one({
            'name': name,
            'email': email,
            'message': message
        })
        flash('Feedback submitted successfully!', 'success')
    except Exception as e:
        flash('Error submitting feedback!', 'error')
    
    return redirect(url_for('about'))

@app.route('/get_ai_suggestion')
def get_ai_suggestion():
    # Use ML model for intelligent suggestions
    room = random.choice(['Living Room', 'Bedroom', 'Kitchen', 'Bathroom', 'Workspace'])
    budget = random.uniform(150000, 400000)
    room_size = random.uniform(150, 400)
    
    predicted_style = ml_model.predict_style(room, budget, room_size)
    predicted_cost = ml_model.predict_cost(predicted_style, room_size)
    
    suggestion = {
        'style': predicted_style,
        'room': room,
        'cost': f"₹{predicted_cost:,.0f}",
        'description': f"AI-recommended {predicted_style.lower()} design for your {room.lower()}"
    }
    
    return jsonify(suggestion)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)