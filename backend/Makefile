# Makefile for Resume AI Agent Backend
# Makes common tasks easier - similar to package.json scripts

.PHONY: help install run test clean dev docs

# Default target - show help
help:
	@echo "Resume AI Agent - Backend Commands"
	@echo "=================================="
	@echo ""
	@echo "make install    - Set up virtual environment and install dependencies"
	@echo "make run        - Run the FastAPI server"
	@echo "make dev        - Run server with auto-reload (development mode)"
	@echo "make test       - Run the test agent script"
	@echo "make docs       - Open API documentation in browser"
	@echo "make clean      - Remove virtual environment and cache files"
	@echo "make shell      - Open Python shell with app context"
	@echo ""

# Install dependencies
install:
	@echo "Setting up virtual environment..."
	python3 -m venv venv
	@echo "Installing dependencies..."
	. venv/bin/activate && pip install --upgrade pip
	. venv/bin/activate && pip install -r requirements.txt
	@echo ""
	@echo "✅ Setup complete!"
	@echo "Don't forget to create .env file with your ANTHROPIC_API_KEY"
	@echo ""

# Run the server
run:
	@echo "Starting FastAPI server..."
	. venv/bin/activate && python run.py

# Run in development mode (with auto-reload)
dev:
	@echo "Starting FastAPI server in development mode..."
	. venv/bin/activate && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run test script
test:
	@echo "Running agent test..."
	. venv/bin/activate && python test_agent.py

# Open API docs
docs:
	@echo "Opening API documentation..."
	@open http://localhost:8000/docs || xdg-open http://localhost:8000/docs

# Clean up
clean:
	@echo "Cleaning up..."
	rm -rf venv
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	@echo "✅ Cleanup complete!"

# Python shell
shell:
	@echo "Opening Python shell..."
	. venv/bin/activate && python
