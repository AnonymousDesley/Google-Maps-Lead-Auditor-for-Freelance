"""
Stage 3: Technical Website Audit Engine.
"""

import re
from typing import Dict, Any
import httpx
from bs4 import BeautifulSoup

class WebsiteAuditorEngine:
    def check_ssl(self, url: str) -> bool:
        """Check if site uses secure HTTPS."""
        return url.startswith("https://")

    def audit_website(self, website_url: str, html_content: str) -> Dict[str, Any]:
        """Perform Technical Website Audit."""
        has_ssl = self.check_ssl(website_url)
        has_viewport = False
        has_analytics = False
        detected_cms = "Custom / Static"

        if html_content:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Viewport check
            viewport_tag = soup.find('meta', attrs={'name': re.compile(r'viewport', re.I)})
            has_viewport = viewport_tag is not None

            # Analytics check (GA, GTM, Matomo, Plausible)
            analytics_patterns = [
                r'google-analytics\.com',
                r'googletagmanager\.com',
                r'gtag',
                r'ga\(\'',
                r'analytics\.js'
            ]
            for pattern in analytics_patterns:
                if re.search(pattern, html_content, re.I):
                    has_analytics = True
                    break

            # CMS Detection
            if re.search(r'wp-content|wp-includes', html_content, re.I):
                detected_cms = "WordPress"
                if not has_analytics and re.search(r'elementor|divi', html_content, re.I):
                    detected_cms += " (Page Builder)"
            elif "squarespace.com" in html_content or "sqsp" in html_content:
                detected_cms = "Squarespace"
            elif "wix.com" in html_content or "wixpress" in html_content:
                detected_cms = "Wix"
            elif "webflow.com" in html_content or "wf-site" in html_content:
                detected_cms = "Webflow"

        # Determine primary flaw
        primary_flaw = "None"
        if not has_ssl:
            primary_flaw = "SSL Flaw"
        elif not has_viewport:
            primary_flaw = "Mobile Flaw"
        elif not has_analytics:
            primary_flaw = "Missing Analytics"

        return {
            "has_ssl": has_ssl,
            "has_viewport": has_viewport,
            "has_analytics": has_analytics,
            "detected_cms": detected_cms,
            "primary_flaw": primary_flaw
        }
