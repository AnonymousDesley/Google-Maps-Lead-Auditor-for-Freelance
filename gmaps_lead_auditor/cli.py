"""
CLI UI, Concurrency Pipeline, and Output Exporter.
"""

import asyncio
import csv
import json
import argparse
from typing import List, Dict, Any
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

from gmaps_lead_auditor.config import DEFAULT_NICHES, DEFAULT_LOCATION
from gmaps_lead_auditor.discovery import MapsDiscoveryEngine
from gmaps_lead_auditor.verifier import EmailVerifierEngine
from gmaps_lead_auditor.auditor import WebsiteAuditorEngine
from gmaps_lead_auditor.email_generator import EmailGeneratorEngine

console = Console()

class LeadAuditorPipeline:
    def __init__(self, concurrency_limit: int = 10):
        self.discovery = MapsDiscoveryEngine(concurrency_limit)
        self.verifier = EmailVerifierEngine(concurrency_limit)
        self.auditor = WebsiteAuditorEngine()
        self.generator = EmailGeneratorEngine()

    async def process_lead(self, lead: Dict[str, Any]) -> Dict[str, Any]:
        website = lead.get("website_url", "")
        domain = lead.get("domain", "")

        # Stage 2: Crawl & Verify
        is_us, email, phone, html_content = await self.verifier.crawl_and_verify(website)
        
        if not is_us or not email:
            return None  # Discard unqualified leads

        if phone:
            lead["phone"] = phone

        # Stage 3: Technical Audit
        audit = self.auditor.audit_website(website, html_content)
        
        # Stage 4: Consultative Email
        subject, body = self.generator.generate_email(
            lead["business_name"], lead["niche"], domain, audit
        )

        qualified_lead = {
            "business_name": lead["business_name"],
            "niche": lead["niche"],
            "city_state": lead["city_state"],
            "domain": domain,
            "verified_email": email,
            "phone": lead.get("phone", ""),
            "gmaps_url": lead["gmaps_url"],
            "has_ssl": audit["has_ssl"],
            "has_viewport": audit["has_viewport"],
            "has_analytics": audit["has_analytics"],
            "detected_cms": audit["detected_cms"],
            "primary_flaw": audit["primary_flaw"],
            "email_subject": subject,
            "email_body": body
        }

        return qualified_lead

    def export_results(self, leads: List[Dict[str, Any]], csv_path: str = "gmaps_qualified_leads.csv", json_path: str = "gmaps_qualified_leads.json"):
        if not leads:
            console.print("[bold yellow]No qualified leads found to export.[/bold yellow]")
            return

        # CSV Export
        keys = leads[0].keys()
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(leads)

        # JSON Export
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(leads, f, indent=2)

        console.print(f"[bold green]Successfully exported {len(leads)} qualified lead(s) to '{csv_path}' and '{json_path}'.[/bold green]")


async def run_cli():
    parser = argparse.ArgumentParser(description="gmaps_lead_auditor - Local Lead Discovery & Website Audit Tool")
    parser.add_argument("--niche", type=str, help="Target niche (e.g. 'plumber', 'hvac')")
    parser.add_argument("--location", type=str, default=DEFAULT_LOCATION, help="Target US Location (e.g. 'Dallas, TX')")
    parser.add_argument("--max-results", type=int, default=15, help="Max results per niche")
    args = parser.parse_args()

    niches = [args.niche] if args.niche else DEFAULT_NICHES[:3]
    location = args.location

    console.print(f"[bold cyan]Starting Lead Discovery & Audit for {len(niches)} niche(s) in {location}...[/bold cyan]")

    pipeline = LeadAuditorPipeline()
    all_discovered = []

    # Stage 1: Google Maps Discovery
    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
        for n in niches:
            task = progress.add_task(description=f"Searching Maps for '{n}'...", total=None)
            discovered = await pipeline.discovery.search_gmaps(n, location, max_results=args.max_results)
            all_discovered.extend(discovered)
            progress.remove_task(task)

    console.print(f"[bold green]Discovered {len(all_discovered)} potential lead(s) with websites from Google Maps.[/bold green]")

    # Table for Real-time display
    table = Table(title="Qualified Local Service Business Leads")
    table.add_column("Business Name", style="cyan")
    table.add_column("Niche", style="magenta")
    table.add_column("US Verified", style="green")
    table.add_column("Verified Email", style="yellow")
    table.add_column("Primary Flaw", style="bold red")

    qualified_leads = []

    # Processing Pipeline (Stages 2, 3, 4)
    tasks = [pipeline.process_lead(lead) for lead in all_discovered]
    results = await asyncio.gather(*tasks)

    for res in results:
        if res:
            qualified_leads.append(res)
            table.add_row(
                res["business_name"],
                res["niche"],
                "Yes",
                res["verified_email"],
                res["primary_flaw"]
            )

    console.print(table)
    pipeline.export_results(qualified_leads)
