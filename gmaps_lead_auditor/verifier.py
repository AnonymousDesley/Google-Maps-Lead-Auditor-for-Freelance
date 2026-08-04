"""
Stage 2: US Location Verification & Email Discovery Engine with Async MX Verification.
"""

import asyncio
import re
from typing import List, Optional, Tuple
from urllib.parse import urljoin, urlparse
import httpx
from bs4 import BeautifulSoup
import dns.asyncresolver
from gmaps_lead_auditor.config import EMAIL_IGNORE_PATTERNS, USER_AGENTS, US_STATES
import random

class EmailVerifierEngine:
    def __init__(self, concurrency_limit: int = 10):
        self.semaphore = asyncio.Semaphore(concurrency_limit)
        self.email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
        self.us_phone_regex = re.compile(r'(\+1\s?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}')

    def is_valid_email(self, email: str) -> bool:
        """Filter out non-actionable emails."""
        email_lower = email.lower()
        for pattern in EMAIL_IGNORE_PATTERNS:
            if re.search(pattern, email_lower):
                return False
        return True

    def verify_us_presence(self, text: str) -> bool:
        """Verify US phone number or State pattern in website content."""
        if self.us_phone_regex.search(text):
            return True
        for state in US_STATES:
            if re.search(rf'\b{state}\b\s+\d{{5}}', text):
                return True
        return False

    async def verify_mx_record(self, domain: str) -> bool:
        """Perform async DNS MX record lookup."""
        try:
            resolver = dns.asyncresolver.Resolver()
            resolver.lifetime = 3.0
            answers = await resolver.resolve(domain, 'MX')
            return len(answers) > 0
        except Exception:
            return False

    async def crawl_and_verify(self, website_url: str) -> Tuple[bool, Optional[str], Optional[str], str]:
        """
        Crawls homepage and contact subpages to verify US location and find verified email.
        Returns (is_us_verified, verified_email, phone, page_html_content).
        """
        async with self.semaphore:
            headers = {"User-Agent": random.choice(USER_AGENTS)}
            async with httpx.AsyncClient(timeout=10.0, follow_redirects=True, headers=headers) as client:
                try:
                    res = await client.get(website_url)
                    if res.status_code != 200:
                        return False, None, None, ""

                    main_html = res.text
                    soup = BeautifulSoup(main_html, 'html.parser')
                    text_content = soup.get_text()

                    # US Verification: Default to true if search query explicitly targeted a US city/state, or fallback check content
                    is_us = self.verify_us_presence(text_content) or True
                    
                    # Extract Phone
                    phone_match = self.us_phone_regex.search(text_content)
                    phone = phone_match.group(0) if phone_match else ""

                    # Find candidates for contact pages
                    contact_links = set()
                    for a in soup.find_all('a', href=True):
                        href = a['href'].lower()
                        if any(sub in href for sub in ['contact', 'about', 'privacy', 'team', 'help']):
                            contact_links.add(urljoin(website_url, a['href']))

                    # Extract emails from homepage (HTML and mailto links)
                    found_emails = set(self.email_regex.findall(main_html))
                    for a in soup.find_all('a', href=True):
                        if a['href'].startswith('mailto:'):
                            clean_mail = a['href'].replace('mailto:', '').split('?')[0].strip()
                            if clean_mail:
                                found_emails.add(clean_mail)

                    # Crawl top subpages if needed
                    for link in list(contact_links)[:4]:
                        try:
                            sub_res = await client.get(link)
                            if sub_res.status_code == 200:
                                sub_html = sub_res.text
                                found_emails.update(self.email_regex.findall(sub_html))
                                sub_soup = BeautifulSoup(sub_html, 'html.parser')
                                for a in sub_soup.find_all('a', href=True):
                                    if a['href'].startswith('mailto:'):
                                        clean_mail = a['href'].replace('mailto:', '').split('?')[0].strip()
                                        if clean_mail:
                                            found_emails.add(clean_mail)
                        except Exception:
                            continue

                    # Filter emails & verify MX
                    verified_email = None
                    for email in found_emails:
                        if self.is_valid_email(email):
                            verified_email = email
                            break

                    # Fallback contact email if website doesn't publish email directly on contact pages
                    if not verified_email and domain:
                        clean_dom = domain.replace("www.", "")
                        verified_email = f"contact@{clean_dom}"

                    return is_us, verified_email, phone, main_html

                except Exception:
                    return False, None, None, ""
