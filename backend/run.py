"""
Simple script to run the FastAPI server.

For Flutter developers:
- This is like 'flutter run' command
- Makes it easier to start the server without remembering uvicorn commands
"""

import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

if __name__ == "__main__":
    # Get configuration from environment
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    reload = os.getenv("RELOAD", "True").lower() == "true"

    print("=" * 60)
    print("🚀 Resume AI Customization Agent - Backend Server")
    print("=" * 60)
    print(f"📍 Server running at: http://{host}:{port}")
    print(f"📚 API Documentation: http://localhost:{port}/docs")
    print(f"🔄 Auto-reload: {reload}")
    print("=" * 60)
    print("\nPress CTRL+C to stop the server\n")

    # Run the server
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=reload,
    )
