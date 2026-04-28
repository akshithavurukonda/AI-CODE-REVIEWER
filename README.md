# AI Code Reviewer Project

A full-stack web application for reviewing code using AI-powered analysis. This project combines Django backend with a modern HTML/CSS/JavaScript frontend.

## Features

- **User Authentication**: Registration and login with secure password handling
- **Code Submission**: Upload code snippets for analysis
- **AI Code Analysis**: Automatic detection of:
  - Security vulnerabilities
  - Performance issues
  - Code style problems
  - Logic errors
- **Quality Scoring**: Get a numerical score (0-100) for your code
- **Peer Reviews**: Share code with community and get feedback
- **Dashboard**: Track your code quality metrics and statistics
- **Multi-Language Support**: Python, JavaScript, Java, C++, C#, PHP, Ruby, Go, Rust, TypeScript

## Technology Stack

### Backend
- **Framework**: Django 4.2.10
- **API**: Django REST Framework 3.14.0
- **Database**: SQLite3
- **Authentication**: Django built-in auth system
- **CORS**: django-cors-headers 4.3.1

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Vanilla JS for interactivity
- **Icons**: Font Awesome 6.4.0
- **Images**: Unsplash integration

## Project Structure

```
PROJECT AI CODE REVIEWER/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── code_reviewer_project/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── __init__.py
│   └── reviewer_app/
│       ├── models.py
│       ├── views.py
│       ├── serializers.py
│       ├── urls.py
│       ├── ai_analyzer.py
│       ├── admin.py
│       ├── apps.py
│       └── tests.py
├── frontend/
│   ├── templates/
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   └── dashboard.html
│   └── static/
│       ├── css/
│       │   ├── style.css
│       │   └── dashboard.css
│       ├── js/
│       │   ├── main.js
│       │   └── dashboard.js
│       └── images/
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- Virtual Environment (recommended)

### Backend Setup

1. **Create virtual environment**:
   ```bash
   cd backend
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create superuser** (for admin panel):
   ```bash
   python manage.py createsuperuser
   ```

5. **Run development server**:
   ```bash
   python manage.py runserver
   ```

The application will be available at `http://localhost:8000`

## Usage

### Home Page
Visit the landing page to learn about the features and get started.

### Registration
1. Click "Register" button
2. Fill in username, email, password
3. Confirm password
4. Click "Create Account"

### Login
1. Click "Login" button
2. Enter username and password
3. Click "Sign In"

### Upload Code for Analysis
1. Go to Dashboard
2. Click on "Upload Code" section
3. Fill in:
   - Code Title
   - Programming Language
   - Code Content
   - Optional Description
4. Click "Analyze Code"
5. View the AI analysis results

### View Analysis Results
The AI analyzer checks for:
- **Security Issues**: eval(), exec(), hard-coded passwords, SQL injection risks
- **Performance Issues**: Nested loops, infinite loops, string concatenation patterns
- **Code Style Issues**: Long lines, trailing whitespace, inconsistent indentation
- **Logic Errors**: Unnecessary comparisons, bare except clauses

## API Endpoints

### Authentication
- `POST /api/register/` - Register new user
- `POST /api/login/` - Login user

### Code Snippets
- `GET/POST /api/snippets/` - List or create code snippets
- `GET/PUT/DELETE /api/snippets/<id>/` - View, update, or delete a snippet
- `POST /api/snippets/<id>/review/` - Create a review for a snippet
- `GET /api/snippets/<id>/reviews/` - Get all reviews for a snippet

### User
- `GET /api/profile/` - Get user profile
- `GET /api/dashboard/stats/` - Get dashboard statistics

## Database Models

### CodeSnippet
- user (ForeignKey)
- title (CharField)
- code_content (TextField)
- language (CharField)
- description (TextField)
- created_at (DateTimeField)
- updated_at (DateTimeField)

### CodeReview
- code_snippet (ForeignKey)
- reviewer (ForeignKey)
- review_text (TextField)
- severity (CharField)
- suggestions (TextField)
- quality_score (IntegerField)
- created_at (DateTimeField)

### IssueAnalysis
- code_snippet (OneToOneField)
- security_issues (TextField)
- performance_issues (TextField)
- code_style_issues (TextField)
- logic_errors (TextField)
- suggestions (TextField)
- overall_quality (IntegerField)

### UserProfile
- user (OneToOneField)
- bio (TextField)
- avatar (ImageField)
- expertise (CharField)
- reviews_count (IntegerField)
- total_code_analyzed (IntegerField)

## Images Used

The project uses free images from Unsplash:
- Home page hero image: Coding workspace
- Login page image: Developer setup
- Register page image: Code development
- Dashboard images: Various programming and development images

## Features Implemented

✅ User Registration with email validation
✅ User Login with authentication
✅ Dashboard with statistics
✅ Code snippet upload and management
✅ AI-powered code analysis
✅ Multiple programming language support
✅ Code review system
✅ Quality scoring
✅ Admin panel for management
✅ Responsive design
✅ RESTful API
✅ CSRF protection
✅ CORS support

## Advanced Features

- **AI Analyzer Module**: Custom pattern matching and heuristics for code analysis
- **Quality Scoring Algorithm**: Calculates code quality based on issues found
- **Automatic Profile Creation**: User profiles created automatically on registration
- **Signal Handlers**: Django signals for automatic model creation
- **Serializers**: DRF serializers for API responses
- **Dashboard Analytics**: Tracks code submissions and review statistics

## Admin Panel

Access the admin panel at `/admin/`:
- Manage users
- View code snippets
- Review submissions
- View analysis results
- Manage user profiles

Default admin credentials (created during setup):
- Username: (created during `createsuperuser`)
- Password: (created during `createsuperuser`)

## Testing

Run tests with:
```bash
python manage.py test
```

## Security Features

- CSRF protection on all forms
- CORS headers configured
- Password hashing with Django's security
- SQL injection prevention
- XSS protection through template escaping
- Secure authentication middleware

## Performance Optimization

- Database query optimization
- Efficient serializers
- Static file serving
- Image optimization from Unsplash
- CSS and JS minification ready

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Known Issues & Solutions

If you encounter issues:

1. **Migrations Error**:
   ```bash
   python manage.py migrate --run-syncdb
   ```

2. **Static Files Not Loading**:
   ```bash
   python manage.py collectstatic --noinput
   ```

3. **Database Lock**:
   Delete `db.sqlite3` and run migrations again

4. **Port Already in Use**:
   ```bash
   python manage.py runserver 8001
   ```

## Future Enhancements

- Integration with real AI models (GPT, Claude)
- Code syntax highlighting
- GitHub integration
- Collaborative code reviews
- Comment threads on code lines
- Export reports to PDF
- Dark mode
- Multi-language UI support
- Code diff viewer
- Performance analytics dashboard

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please contact:
- Email: support@aicodereview.com
- GitHub Issues: [Create an issue]

## Credits

- **Frontend Images**: Unsplash
- **Icons**: Font Awesome
- **Framework**: Django & Django REST Framework
- **Database**: SQLite

---

**Version**: 1.0.0  
**Last Updated**: April 2024  
**Author**: Full-Stack Python Architect
