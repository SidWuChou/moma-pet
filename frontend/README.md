# MomaPet Frontend

React-based web UI for MomaPet AI Pet Monitor.

## Quick Start

```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm build
```

## Features

- 📱 Real-time pet status monitoring
- 📊 Activity charts and analytics
- 🔔 Notification settings
- 📅 Daily reports
- 🎨 Beautiful responsive UI

## Project Structure

```
frontend/
├── src/
│   ├── App.jsx          # Main app component
│   ├── App.css          # App styles
│   ├── components/      # Reusable components
│   ├── pages/           # Page components
│   ├── services/        # API services
│   └── index.js         # Entry point
├── public/
│   └── index.html       # HTML template
├── package.json         # Dependencies
└── README.md            # This file
```

## API Integration

The frontend connects to the backend API at `http://localhost:8000/api`.

See [API.md](../API.md) for endpoint documentation.

## Development

```bash
# Start dev server
npm start

# Run tests
npm test

# Build for production
npm build
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
