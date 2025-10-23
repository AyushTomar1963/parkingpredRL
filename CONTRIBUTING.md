# Contributing to RL Experiments

Thank you for your interest in contributing! Here are some guidelines.

## Development Setup

1. Fork the repository
2. Clone your fork
3. Create a virtual environment
4. Install dependencies: `pip install -r requirements.txt`

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and modular

## Adding New Algorithms

1. Create a new file in `agents/` directory
2. Follow the existing structure:
   - Import necessary libraries
   - Define agent class or function
   - Include docstrings
   - Add `if __name__ == "__main__"` block for testing
3. Update README.md with algorithm description
4. Add dependencies to requirements.txt if needed

## Testing

- Test your code before submitting
- Ensure it runs on both CPU and GPU (if applicable)
- Verify compatibility with Gymnasium environments

## Pull Request Process

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit PR with clear description
5. Reference any related issues

## Questions?

Open an issue for discussion before major changes.
