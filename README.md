# Google Maps Lead Auditor

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, high-performance Python CLI tool built using `asyncio`, `playwright`, `httpx`, `beautifulsoup4`, and `dnspython`. It discovers US-based local service businesses from Google Maps, verifies active emails, performs technical website audits, and generates consultative cold emails.

---

## Key Features

- **Google Maps Discovery Engine**: Automated query execution targeting US local service niches.
- **US Location Verification**: Validates US phone formats (`(XXX) XXX-XXXX`) and valid US state code patterns.
- **Deep Email Discovery & Async MX Verification**: Crawls contact subpages (`/contact`, `/about`, `/privacy`) and performs async DNS lookup.
- **Technical Website Audit**:
  - SSL Encryption Check
  - Viewport & Mobile Responsiveness Audit
  - Google Analytics & Tag Manager Detection
  - CMS Identification (WordPress, Squarespace, Wix, Webflow, Custom)
- **Consultative Cold Email Generator**: Dynamic outreach drafting based on flagged site flaws.
- **Rich Terminal UI**: Real-time progress display and lead qualification tables.
- **Export Formats**: Structured output generated in `gmaps_qualified_leads.csv` and `gmaps_qualified_leads.json`.

---

## Installation

```bash
git clone https://github.com/AnonymousDesley/Google-Maps-Lead-Auditor-for-Freelance.git
cd Google-Maps-Lead-Auditor-for-Freelance

# Activate virtual environment
source venv/bin/activate

# Install dependencies and Playwright browser binaries
pip install -r requirements.txt
playwright install chromium
```

---

## Usage

### Run Default Multi-Niche Audit

```bash
python main.py
```

### Target Custom Niche & Location

```bash
python main.py --niche "hvac" --location "Dallas, TX"
```

---

## Output Data Schema

Fully qualified leads are exported with the following schema:

| Column Name | Description |
|---|---|
| `business_name` | Name of the local service business |
| `niche` | Target industry niche |
| `city_state` | Target US location |
| `domain` | Core business domain |
| `verified_email` | Verified contact email address |
| `phone` | Extracted phone number |
| `gmaps_url` | Google Maps listing URL |
| `has_ssl` | Boolean SSL check |
| `has_viewport` | Boolean mobile viewport check |
| `has_analytics` | Boolean analytics tracking check |
| `detected_cms` | Identified CMS platform |
| `primary_flaw` | Key technical deficiency flagged |
| `email_subject` | Tailored email subject line |
| `email_body` | Consultative email outreach body |
