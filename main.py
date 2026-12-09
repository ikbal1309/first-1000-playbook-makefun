"""Generate a concise, concrete 7-day $1,000 AI-agent playbook."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

PLAYBOOK = (
    "Offer: $275 1-page mobile quote sites for local plumbers/HVAC shops "
    "(20+ Google reviews, no/broken site).\n"
    "Startup: $0 upfront (free-tier AI agent, Cloudflare Pages, phone/Gmail); "
    "buy $20 API credits from sale #1.\n"
    "\n"
    "7-day plan:\n"
    "- Day 1 (ramp): Agent exports 80 Maps targets to CSV and builds 1 HTML "
    "template (click-to-call, reviews, Formspree form).\n"
    "- Days 2-5: Agent deploys 20 live previews/day; you SMS each Maps cell: "
    '"Made a quote page for [Shop]: [link] - $275 to go live." Expect 95% '
    "no/ignored (80 pitched -> 4 buyers).\n"
    "- Days 4-6: Collect on approval via Zelle (instant) or Square instant "
    "payout; agent edits and links their domain (<1 hr/site).\n"
    "\n"
    "Math: 4 x $275 = $1,100 - $33 card (2.9%+$0.30) - $19 instant fee - "
    "$20 API = $1,028 net in bank by Day 7.\n"
    "\n"
    "Start now: List 20 local plumbers with no site on Google Maps and have "
    "your agent build preview #1 today.\n"
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(PLAYBOOK, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
