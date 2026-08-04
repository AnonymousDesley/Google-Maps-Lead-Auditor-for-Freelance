"""
Configuration module for Google Maps Lead Auditor.
Defines target niches, location defaults, rate limits, user agents, and pattern filters.
"""

# Default high-response target niches
DEFAULT_NICHES = [
    "Plumber",
    "HVAC Contractor",
    "Electrician",
    "Roofing Contractor",
    "Law Firm",
    "CPA",
    "Commercial Insurance Broker",
    "Dental Clinic",
    "Orthodontist",
    "Commercial Tree Service",
]

DEFAULT_LOCATION = "Dallas, TX"

# Non-actionable email patterns
EMAIL_IGNORE_PATTERNS = [
    r"sentry\.io",
    r"wixpress\.com",
    r"example\.com",
    r"schema\.org",
    r"domain\.com",
    r"png$",
    r"jpg$",
    r"jpeg$",
    r"gif$",
    r"svg$",
    r"webp$",
]

# Browser User-Agents for rotation
USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15",
]

# Standard US State Codes for location validation
US_STATES = {
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
}
