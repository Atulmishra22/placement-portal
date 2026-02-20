# Placement Portal - Frontend

Vue 3 + Vite frontend for the Placement Portal application.

## Tech Stack

- **Vue 3**: Progressive JavaScript framework
- **Vite**: Next-generation frontend tooling
- **Vue Router**: Official routing library
- **Pinia**: State management
- **Axios**: HTTP client

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Environment Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

### 3. Run Development Server

```bash
npm run dev
```

The application will start at `http://localhost:5173`

### 4. Build for Production

```bash
npm run build
```

### 5. Preview Production Build

```bash
npm run preview
```

## Project Structure

```
frontend/
├── public/                  # Static assets
├── src/
│   ├── assets/             # Images, fonts, etc.
│   ├── components/         # Reusable components
│   ├── views/              # Page components
│   ├── router/             # Vue Router configuration
│   ├── stores/             # Pinia stores
│   ├── services/           # API services
│   ├── utils/              # Utility functions
│   ├── App.vue             # Root component
│   ├── main.js             # Application entry point
│   └── style.css           # Global styles
├── index.html              # HTML template
├── vite.config.js          # Vite configuration
└── package.json            # Dependencies
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Features

### For Students
- Create and manage profile
- Browse available jobs
- Apply to jobs
- Track application status
- Update resume and documents

### For Companies
- Create company profile
- Post job openings
- View applications
- Shortlist candidates
- Manage job postings

### For Admins
- Dashboard with analytics
- Manage users (students & companies)
- Monitor applications
- Approve/reject registrations
- System configuration

## State Management (Pinia Stores)

- **auth**: Authentication and user management
- **student**: Student profiles and data
- **company**: Company profiles and data
- **job**: Job postings and management
- **application**: Application tracking

## API Integration

All API calls are made through the `api` service defined in `src/services/api.js`. The service includes:
- Automatic token injection
- Error handling
- Response interceptors
- Base URL configuration
