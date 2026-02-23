# Cognify Labs - Frontend

React + Next.js 14 frontend for the Cognify Labs AI learning platform.

## Features

- 🎨 Modern UI with Tailwind CSS
- 📱 Fully responsive design
- 🚀 Next.js 14 App Router
- 📁 File uploads (YouTube, PDF)
- 📇 Flashcard browser
- ❓ Interactive quizzes
- 💬 AI chat interface
- 📊 Session management

## Quick Start

### Prerequisites

- Node.js 16+
- npm 7+

### Installation

```bash
cd frontend
npm install
```

### Environment Setup

Create `.env.local`:

```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

### Development Server

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

### Build for Production

```bash
npm run build
npm start
```

## Project Structure

```
frontend/
├── app/                    # Next.js 14 app router pages
│   ├── layout.tsx
│   ├── page.tsx           # Home page
│   ├── dashboard/         # Dashboard page
│   ├── upload/            # Upload page
│   ├── flashcards/        # Flashcards page
│   ├── quiz/              # Quiz page
│   └── chat/              # Chat page
├── components/
│   ├── common/            # Shared components (Header, Footer, etc.)
│   ├── cards/             # Card components
│   ├── forms/             # Form components
│   └── layout/            # Layout components
├── hooks/                 # React hooks (useApi, useForm, etc.)
├── store/                 # Zustand state management
├── lib/                   # Utilities and constants
├── styles/                # Global styles and Tailwind config
└── public/                # Static assets
```

## Key Components

### Pages

- **Home** - Landing page with features
- **Dashboard** - View and manage sessions
- **Upload** - Upload YouTube videos or PDFs
- **Flashcards** - Browse and study flashcards
- **Quiz** - Interactive quiz interface
- **Chat** - AI chat assistant

### Components

- **Header** - Navigation header
- **Footer** - Footer with links
- **FlashcardCard** - Flippable flashcard
- **QuizCard** - Quiz question with options
- **SearchForm** - Search input with clear button

### Hooks

- `useApi` - API request handling
- `useForm` - Form state management
- `useAuth` - Authentication state
- `useSession` - Session management

### Store (Zustand)

- `useStore` - Main app store with API client
- `sessionStore` - Session management
- `uiStore` - UI state (theme, sidebar, notifications)

## API Integration

API client is pre-configured to connect to the backend at `http://localhost:8000/api/v1`.

Endpoints:
- `POST /videos/process-video` - Process YouTube video
- `POST /pdfs/process-pdf` - Process PDF
- `GET/POST /flashcards` - Manage flashcards
- `GET/POST /quiz` - Quiz endpoints
- `GET/POST /chat` - Chat endpoints

## Styling

- **Tailwind CSS** - Utility-first CSS framework
- **Dark theme** - Navy blue color scheme (#020817)
- **Responsive** - Mobile-first responsive design
- **Custom components** - Reusable UI components with Tailwind classes

## Deployment

### Vercel (Recommended)

```bash
vercel deploy
```

### Docker

```bash
docker build -t cognify-frontend .
docker run -p 3000:3000 cognify-frontend
```

### Manual

```bash
npm run build
npm start
```

## Troubleshooting

### Port already in use

```bash
npm run dev -- -p 3001
```

### API connection issues

Check `NEXT_PUBLIC_API_URL` in `.env.local` matches your backend URL.

### TypeScript errors

```bash
npm run type-check
```

## Learn More

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com)
- [Zustand](https://zustand-demo.vercel.app/)
- [Axios](https://axios-http.com/)
