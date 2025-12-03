# AI-Powered Architecture & Interior Design System

A modern, elegant web application that helps users explore AI-powered architecture and interior design ideas with cost estimation, user authentication, and dynamic design previews.

## Features

- 🏠 **Beautiful Home Page** with hero section and smooth animations
- 🔐 **User Authentication** with login/signup functionality
- 🎨 **Design Styles Gallery** with Modern, Minimalist, Industrial, Bohemian, and Scandinavian styles
- 💰 **Cost Estimation Calculator** with interactive budget planning
- 🤖 **AI Suggestion System** with dynamic design recommendations
- 📱 **Responsive Design** for mobile and desktop
- 🌙 **Dark/Light Mode Toggle**
- 📧 **Contact Form** with database storage

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: MySQL
- **Styling**: Modern CSS with Glassmorphism effects
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Inter)

## Setup Instructions

### 1. Prerequisites
- Python 3.7+
- MySQL Server
- Git (optional)

### 2. Installation

1. **Clone or download the project**
   ```bash
   cd AI_Design_App
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup MySQL Database**
   - Start your MySQL server
   - Create the database by running the SQL file:
   ```bash
   mysql -u root -p < database/ai_design_db.sql
   ```

4. **Configure Database Connection**
   - Open `app.py`
   - Update the database configuration:
   ```python
   db_config = {
       'host': 'localhost',
       'user': 'your_mysql_username',
       'password': 'your_mysql_password',
       'database': 'ai_design_db'
   }
   ```

5. **Run the Application**
   ```bash
   python app.py
   ```

6. **Access the Application**
   - Open your browser and go to: `http://localhost:5000`

## Project Structure

```
AI_Design_App/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── static/
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   ├── js/
│   │   └── script.js     # JavaScript functionality
│   └── images/           # Image assets (placeholder)
├── templates/
│   ├── index.html        # Home page
│   ├── login.html        # Login/Signup page
│   ├── designs.html      # Design styles gallery
│   ├── estimate.html     # Cost estimation calculator
│   └── about.html        # About page with contact form
└── database/
    └── ai_design_db.sql  # Database schema
```

## Usage

1. **Home Page**: Browse the introduction and features
2. **Login/Signup**: Create an account or login to access designs
3. **Designs**: Explore different interior design styles and get AI recommendations
4. **Estimate**: Calculate costs for your interior design project
5. **About**: Learn more about the system and contact us

## Features in Detail

### AI Suggestions
- Random design recommendations from predefined styles
- Dynamic cost estimation based on room size and style
- Interactive "Generate New Idea" functionality

### Cost Calculator
- Input room size, preferred style, and budget range
- Automatic cost calculation using style multipliers
- Detailed cost breakdown information

### User Authentication
- Secure password hashing using Werkzeug
- Session management for logged-in users
- MySQL database storage for user accounts

### Responsive Design
- Mobile-first approach
- Glassmorphism UI effects
- Smooth animations and transitions
- Dark/Light mode toggle

## Database Schema

### Users Table
- `id` (INT, Primary Key)
- `username` (VARCHAR, Unique)
- `email` (VARCHAR, Unique)
- `password` (VARCHAR, Hashed)
- `created_at` (TIMESTAMP)

### Feedback Table
- `id` (INT, Primary Key)
- `name` (VARCHAR)
- `email` (VARCHAR)
- `message` (TEXT)
- `created_at` (TIMESTAMP)

## Customization

### Adding New Design Styles
1. Update the `design_suggestions` list in `app.py`
2. Add corresponding images to the designs.html template
3. Update the style options in estimate.html

### Modifying Cost Calculation
- Edit the `calculate_estimate` route in `app.py`
- Adjust the `style_multiplier` values for different pricing

### Styling Changes
- Modify `static/css/style.css` for visual updates
- Update CSS variables in `:root` for color scheme changes

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure MySQL server is running
   - Check database credentials in `app.py`
   - Verify database exists: `SHOW DATABASES;`

2. **Module Not Found Error**
   - Install requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Port Already in Use**
   - Change port in `app.py`: `app.run(debug=True, port=5001)`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions, use the contact form in the About page or create an issue in the repository.