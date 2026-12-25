# SafeLink

**SafeLink** is an open-source URL analysis tool designed to identify potentially suspicious URLs using basic security heuristics.

The project aims to help users understand common warning signs associated with potentially unsafe links.

## Features

- URL parsing and normalization
- HTTPS usage detection
- IP address detection
- Suspicious keyword detection
- Risk score calculation
- Warning messages explaining detected indicators

## Project Structure

```text
SafeLink/
├── app/
│   ├── __init__.py
│   └── analyzer.py
├── tests/
│   └── test_analyzer.py
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/rxmeee/SafeLink.git
cd SafeLink
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

## Usage

Run the URL analyzer:

```bash
python -m app.analyzer
```

The analyzer currently checks:
- Whether HTTPS is used
- Whether the URL contains an IP address
- Whether suspicious keywords appear in the URL

## Running Tests

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

## Current Limitations

SafeLink is an early-stage educational project.

- Risk scores are heuristic-based and are not scientifically calibrated.
- HTTPS does not guarantee that a website is safe.
- Suspicious keywords alone cannot establish malicious intent.
- The tool does not currently use external threat intelligence databases.

**SafeLink should not be used as the sole method for determining whether a URL is safe.**

## Roadmap

- [ ] Improve URL validation and normalization
- [ ] Add domain reputation checks
- [ ] Improve phishing detection logic
- [ ] Expand unit test coverage
- [ ] Develop a command-line interface
- [ ] Add automated security testing

## Contributing

Contributions, suggestions, and bug reports are welcome.

Please open an issue before submitting major changes.

## License

License information will be added when the project license is selected.

---

**Project:** SafeLink  
**Repository:** https://github.com/rxmeee/SafeLink