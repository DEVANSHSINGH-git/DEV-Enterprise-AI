# Contributing to DEV Enterprise AI Platform

Thank you for your interest in contributing to DEV! This document provides guidelines and procedures for participating in our open-source project.

## 🎯 Code of Conduct

Please read and adhere to our [Code of Conduct](CODE_OF_CONDUCT.md) in all community interactions.

## 📋 Getting Started

### 1. Fork & Clone

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR-USERNAME/DEV-Enterprise-AI.git
cd DEV-Enterprise-AI

# Add upstream remote
git remote add upstream https://github.com/DEVANSHSINGH-git/DEV-Enterprise-AI.git
```

### 2. Environment Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r dev-agent/requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8 mypy
```

### 3. Create Feature Branch

```bash
# Update from upstream
git fetch upstream
git checkout upstream/main

# Create feature branch
git checkout -b feature/your-feature-name
# or for bug fixes
git checkout -b fix/your-bug-fix
```

## 💻 Development Workflow

### Code Style

**Python Code Standards:**
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) guidelines
- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use type hints for function signatures

**Formatting Tools:**
```bash
# Auto-format code
black dev-agent/ --line-length 100

# Lint code
flake8 dev-agent/ --max-line-length 100

# Type checking
mypy dev-agent/
```

### Commit Messages

Follow conventional commits format:

```
type(scope): subject

body

footer
```

**Types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting, semicolons, etc)
- `refactor:` Code refactoring without feature changes
- `perf:` Performance improvements
- `test:` Test additions or modifications
- `chore:` Dependency or tooling updates

**Example:**
```
feat(avatars): add data visualization capability to DataAnalyst avatar

- Implement Plotly integration for chart generation
- Add export functionality for visualization objects
- Include UI components for chart customization

Closes #123
```

## 🧪 Testing Requirements

All contributions must include tests:

```bash
# Run test suite
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=dev-agent --cov-report=html

# Run specific test
pytest tests/test_suite.py::TestClassName::test_method_name -v
```

### Test Coverage Standards
- Minimum 80% code coverage required
- New features require >85% coverage
- All public APIs must have test coverage
- Integration tests for external service calls

### Writing Tests

```python
import pytest
from dev_agent.avatars import CodeWriter

class TestCodeWriter:
    """Test suite for CodeWriter avatar."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.avatar = CodeWriter()
    
    def test_initialization(self):
        """Test avatar initialization."""
        assert self.avatar.name == "Code Writer"
        assert self.avatar.persona is not None
    
    def test_code_generation(self):
        """Test code generation capability."""
        prompt = "Generate a Python function to calculate factorial"
        result = self.avatar.process_input(prompt)
        assert result is not None
        assert "def" in result or "function" in result.lower()
    
    @pytest.mark.integration
    def test_with_llm_provider(self):
        """Test with actual LLM provider (requires API key)."""
        # Integration test with actual LLM
        pass
```

## 📝 Documentation

### Docstring Format

Use Google-style docstrings:

```python
def orchestrate_avatars(user_input: str, avatar_type: str) -> str:
    """Route user input to appropriate avatar based on type.
    
    This function implements intelligent avatar routing by analyzing the
    user input context and selecting the most appropriate avatar for
    task execution.
    
    Args:
        user_input (str): The user's request or query.
        avatar_type (str): The type of avatar to route to. Must be one of:
            'code_writer', 'data_analyst', 'research_ranger', etc.
    
    Returns:
        str: The avatar's response to the user input.
    
    Raises:
        ValueError: If avatar_type is not recognized.
        RuntimeError: If avatar execution fails.
    
    Example:
        >>> result = orchestrate_avatars(
        ...     "Generate a Python API",
        ...     "code_writer"
        ... )
        >>> print(result)
        # Generated Python code...
    """
    pass
```

### README Updates

When adding features, update relevant README sections:
- Feature list in main README
- Relevant documentation files
- API reference if applicable
- Examples section

## 🔄 Pull Request Process

### Before Submitting

1. **Rebase & Clean History**
   ```bash
   git fetch upstream
   git rebase upstream/main
   git squash commits if necessary
   ```

2. **Run All Quality Checks**
   ```bash
   black dev-agent/ --line-length 100
   flake8 dev-agent/ --max-line-length 100
   mypy dev-agent/
   pytest tests/ --cov=dev-agent --cov-report=term-missing
   ```

3. **Create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   # Create PR on GitHub
   ```

### PR Template

```markdown
## Description
Brief description of changes and why they're needed.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issues
Closes #123

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] Tests passing (pytest)
- [ ] Coverage maintained/increased
- [ ] No new warnings introduced
```

### Review Process

1. At least 1 maintainer review required
2. All CI checks must pass
3. Coverage must not decrease
4. No merge conflicts
5. Squash & merge strategy

## 🐛 Bug Reporting

### Issue Template

```markdown
## Description
Clear description of the bug.

## Steps to Reproduce
1. Step 1
2. Step 2
3. ...

## Expected Behavior
What should happen.

## Actual Behavior
What actually happens.

## Environment
- OS: [Windows/Linux/macOS]
- Python: [3.13]
- LLM Provider: [Groq/OpenAI/etc]

## Logs/Errors
```
Relevant error messages or logs
```

## Possible Solution
[Optional] Suggestions for fixing
```

## 🎓 Architecture Guidelines

### Adding New Avatars

1. **Inherit from BaseAvatar**
   ```python
   from dev_agent.avatars.base_avatar import BaseAvatar
   
   class NewAvatar(BaseAvatar):
       def __init__(self):
           super().__init__()
           self.name = "New Avatar"
           self.persona = "..."
   ```

2. **Implement Required Methods**
   - `process_input(user_input: str) -> str`
   - `get_system_prompt() -> str`
   - `get_extra_context() -> dict` (optional)

3. **Register in Config**
   - Add to `avatars.py` config file
   - Update avatar list in UI

### Adding New Integrations

1. **Create Integration Module**
   ```python
   # dev_agent/integrations/new_service.py
   class NewServiceClient:
       def __init__(self, api_key: str):
           self.api_key = api_key
       
       def authenticate(self) -> bool:
           pass
       
       def perform_action(self) -> Any:
           pass
   ```

2. **Register in ServiceManager**
   - Add to service registry
   - Include health checks
   - Add error handling

3. **Document API Usage**
   - Update API_REFERENCE.md
   - Include authentication setup
   - Provide usage examples

## 📚 Documentation Standards

- Use clear, professional language
- Include code examples
- Provide context and rationale
- Link to related documentation
- Update table of contents when adding sections

## ⚡ Performance Considerations

- Avatar response time: <2 seconds
- API call timeouts: 30 seconds with retry
- Database queries: Must be indexed
- Streaming should be non-blocking
- Memory usage monitoring required

## 🚀 Release Process

1. **Version Numbering**: Semantic Versioning (MAJOR.MINOR.PATCH)
2. **Changelog**: Update CHANGELOG.md
3. **Tag Release**: `git tag v1.0.0`
4. **GitHub Release**: Create release notes

## 📞 Questions & Support

- GitHub Issues: For bug reports and features
- GitHub Discussions: For questions and ideas
- Email: contact@example.com for security issues

## 🙏 Recognition

All contributors are recognized in:
- CONTRIBUTORS.md
- GitHub contributors page
- Release notes

---

**Thank you for contributing to DEV!** Your participation helps make this project better for everyone. 🎉
