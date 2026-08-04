"""
Stage 4: Consultative Cold Email Generator targeting primary technical flaws.
"""

from typing import Tuple, Dict, Any

class EmailGeneratorEngine:
    @staticmethod
    def generate_email(business_name: str, niche: str, domain: str, audit_results: Dict[str, Any]) -> Tuple[str, str]:
        """
        Generates tailored subject line and body text based on identified flaw.
        Returns (email_subject, email_body).
        """
        flaw = audit_results.get("primary_flaw", "None")

        if flaw == "SSL Flaw":
            subject = f"Quick security question regarding {domain}"
            body = (
                f"Hi team at {business_name},\n\n"
                f"I was recently checking local {niche} options in your area and noticed your site ({domain}) is currently flagged with a 'Not Secure' warning due to missing SSL encryption.\n\n"
                f"Modern browsers like Chrome warn prospective callers before loading non-HTTPS sites, which often drives high-intent leads straight to competitors.\n\n"
                f"Fixing this usually takes less than an hour. Would you be open to a quick 5-minute fix or guide to secure your site?\n\n"
                f"Best regards,\nLead Audit Team"
            )

        elif flaw == "Mobile Flaw":
            subject = f"Mobile display issue on {domain}"
            body = (
                f"Hi team at {business_name},\n\n"
                f"I was looking over your website ({domain}) on mobile while searching for local {niche} providers. I noticed the pages aren't configuring properly for mobile screens (missing standard viewport responsiveness).\n\n"
                f"Over 65% of emergency local searches happen on mobile devices. When layout tags are missing, mobile callers struggle to tap your contact phone buttons.\n\n"
                f"I have a quick mock-up showing how to fix your mobile layout code. Would you like me to send it over?\n\n"
                f"Best regards,\nLead Audit Team"
            )

        elif flaw == "Missing Analytics Hook" or flaw == "Missing Analytics":
            subject = f"Tracking local ROI for {business_name}"
            body = (
                f"Hi team at {business_name},\n\n"
                f"I did a quick audit of {domain} while analyzing top {niche} leaders in your market. It looks like Google Analytics / Tag Manager tracking is currently missing from your domain.\n\n"
                f"Without conversion tracking, it's impossible to measure which local search terms or Google Maps views are turning into booked calls.\n\n"
                f"Would you be interested in a brief setup plan to track where your top leads are coming from?\n\n"
                f"Best regards,\nLead Audit Team"
            )

        else:
            subject = f"Optimization feedback for {domain}"
            body = (
                f"Hi team at {business_name},\n\n"
                f"Great job building a solid presence for {business_name}! I ran a technical check on {domain} and everything looks technically sound.\n\n"
                f"If you ever need help scaling your local Google Maps visibility and lead conversions, we'd love to chat.\n\n"
                f"Best regards,\nLead Audit Team"
            )

        return subject, body
