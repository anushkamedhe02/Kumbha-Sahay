# Nashik Kumbh Mela Management System

A comprehensive web application for managing Nashik Kumbh Mela events with volunteer registration, live maps, accommodation booking, emergency services, and analytics at Ramkund.

## Features

- 🗺️ **Live Interactive Google Maps** with real-time location tracking at Nashik Ramkund
- 🤖 **AI Chatbot** for Nashik Kumbh Mela queries
- 👥 **Volunteer Registration** with ID verification
- 🏠 **Accommodation Booking** system near Sula Vineyards and Pandavleni
- 🚨 **Emergency Services** coordination
- 📊 **Analytics Dashboard** for event management
- 🌐 **Multi-lingual Support** (English, Hindi, Marathi)

## Google Maps Setup

### 1. Get Google Maps API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the following APIs:
   - **Maps JavaScript API**
   - **Geocoding API**
   - **Directions API**
   - **Places API** (optional)
   - **Distance Matrix API** (optional)

4. Create credentials (API Key)
5. Restrict the API key for security:
   - **Application restrictions**: HTTP referrers
   - **Website restrictions**: `localhost:8000`, `127.0.0.1:8000`
   - **API restrictions**: Maps JavaScript API, Geocoding API

### 2. Configure API Key

**Option A: Environment Variable**
```bash
# Create .env file in project root
cp .env.example .env
# Edit .env and add your API key
GOOGLE_MAPS_API_KEY=your_actual_api_key_here
```

**Option B: Django Settings**
Edit `kumbha/settings.py`:
```python
GOOGLE_MAPS_API_KEY = 'your_actual_api_key_here'
```

### 3. Cost Information

- **Free Tier**: 28,000 map loads per month
- **Additional Usage**: $7 per 1,000 requests
- **Directions API**: $5 per 1,000 requests

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd kumbha-sahay
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Google Maps API Key** (see above)

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

8. **Compile translations**
   ```bash
   python manage.py compilemessages
   ```

9. **Run development server**
   ```bash
   python manage.py runserver
   ```

10. **Access the application**
    - Main site: http://127.0.0.1:8000/
    - Admin panel: http://127.0.0.1:8000/admin/

## Map Features

### Live Location Tracking
- **GPS Integration**: Automatically detects user's location
- **Permission Handling**: Graceful fallback if location access denied
- **Real-time Updates**: Location updates as user moves

### Interactive Features
- **Facility Markers**: All Kumbh Mela facilities marked on map
- **Crowd Heatmaps**: Visual representation of crowd density
- **Traffic Layer**: Live traffic information
- **Directions**: Turn-by-turn navigation to facilities

### Quick Actions
- **Find My Location**: Center map on current position
- **Live Aarti Location**: Navigate to main Aarti site
- **Nearest Medical Camp**: Find closest medical facility
- **Safe Routes**: Show emergency evacuation routes
- **Emergency Contacts**: Quick access to important numbers

## Usage

### For Visitors
1. **Register as Volunteer**: Fill out volunteer registration form
2. **Use Interactive Map**: Navigate facilities and get directions
3. **Chat with Assistant**: Ask questions about the event
4. **Book Accommodation**: Reserve tents/dharamshalas
5. **Access Emergency Services**: Quick emergency contacts

### For Administrators
1. **Admin Dashboard**: http://127.0.0.1:8000/admin/
2. **View Volunteers**: Manage volunteer registrations
3. **Analytics**: Monitor event statistics
4. **Emergency Coordination**: Manage emergency responses

## Technologies Used

- **Backend**: Django 6.0.1
- **Frontend**: Bootstrap 5, JavaScript
- **Database**: SQLite (development), PostgreSQL (production)
- **Maps**: Google Maps JavaScript API
- **Charts**: Chart.js
- **Icons**: Font Awesome, Emoji
- **Internationalization**: Django i18n

## Project Structure

```
kumbha-sahay/
├── kumbha/                 # Main Django project
│   ├── settings.py        # Django settings
│   ├── urls.py           # URL configuration
│   └── wsgi.py           # WSGI configuration
├── volunteers/            # Volunteer management app
├── map/                   # Interactive map app
├── accommodation/         # Accommodation booking app
├── emergency/            # Emergency services app
├── analytics/            # Analytics dashboard app
├── templates/            # HTML templates
├── static/               # Static files (CSS, JS, images)
├── media/                # User uploaded files
├── locale/               # Translation files
└── requirements.txt      # Python dependencies
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation

## Security Notes

- Never commit API keys to version control
- Use environment variables for sensitive data
- Restrict API key usage in Google Cloud Console
- Keep Django SECRET_KEY secure
- Use HTTPS in production