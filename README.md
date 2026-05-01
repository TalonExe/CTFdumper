# CTFdumper

A tool to scrape CTFd challenges into an organized local workspace.

## Setup

### 1. Install Dependencies

```bash
pip install poetry
poetry install
```

### 2. Set Up CTFd Instance (for testing)

If you don't have a CTFd instance to scrape, you can start a local one for testing:

```bash
docker-compose up -d
```

This will start a CTFd instance at `http://localhost:8001`. You'll need to:

1. Access the web interface to create an admin account
2. Generate an API token from the admin panel
3. Add some challenges for testing

### 3. Configure Environment

Copy the example environment file and fill in your values:

```bash
cp .env.example .env
```

Edit `.env` with your CTFd instance details:

```
BASE_URL=http://your-ctfd-instance.com
TOKEN=your_api_token_here
```

## Usage

### Basic Usage

```bash
poetry run python CTFDUMP/main.py
```

This will scrape all visible challenges and save them to an `output/` directory.

### Command Options

- `-o, --output PATH`: Root directory to write challenges into (default: `output/`)
- `--save-raw`: Also save the raw API JSON response for each challenge
- `-v, --verbose`: Enable verbose logging

### Examples

```bash
# Save to custom directory with verbose output
poetry run python CTFDUMP/main.py --output my-challenges --verbose

# Include raw JSON data
poetry run python CTFDUMP/main.py --save-raw
```

## Output Structure

The tool organizes challenges into a hierarchical directory structure:

```
output/
├── category1/
│   ├── challenge-name-1/
│   │   ├── README.md
│   │   ├── raw.json          # (if --save-raw used)
│   │   └── files/            # (if challenge has files)
│   │       ├── file1.txt
│   │       └── file2.zip
│   └── challenge-name-2/
│       └── README.md
└── category2/
    └── another-challenge/
        ├── README.md
        └── files/
            └── attachment.pdf
```

### Challenge README Format

Each challenge directory contains a `README.md` with:

- Challenge name and category
- Points and difficulty
- Number of solves
- Full description
- Connection info (if available)
- List of attached files
- Source CTFd URL

Example:

```markdown
# Challenge Name

**Category:** Web
**Points:** 100
**Difficulty:** Easy
**Solves:** 42

## Description

This is a sample challenge description...

## Files

- `files/flag.txt`

---

_Scraped from https://ctf.example.com_

## TODOs

### High Priority

- [ ] **Dynamic output naming**: Change default output folder from `output/` to use the CTF name (extract from CTFd instance title)
- [ ] **Progress reporting**: Add progress bars and better status updates during scraping

### Medium Priority

- [ ] **Rate limiting**: Respect CTFd API rate limits to avoid being blocked
- [ ] **Incremental updates**: Only download new/changed challenges instead of full scrape

### Future Features

- [ ] **Write-up integration**: Link to personal write-ups or auto-create write-up templates
- [ ] **Export formats**: Support exporting to PDF, JSON, or other formats
- [ ] **Challenge hints**: Scrape and include hint information when available
- [ ] **Docker containerization**: Package the tool itself as a Docker container for easy deployment
```
