#!/usr/bin/env python3
"""
Timeline Calculator with ASCII Visualization
Calculates proposal timeline from deadline and generates visual timeline bars.

Usage:
    python3 timeline-calculator.py --deadline "2026-02-26" --phases "Analysis:3,Development:8,Review:3,Submit:1"
"""
import argparse
from datetime import datetime, timedelta
from typing import List, Tuple, Dict
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class TimelineCalculator:
    """Calculate and visualize proposal timelines"""

    PHASE_NAMES = {
        1: "Analysis & Strategy",
        2: "Content Development",
        3: "Review & Refinement",
        4: "Finalization & Submission"
    }

    def __init__(self, deadline: datetime, current_date: datetime = None):
        self.deadline = deadline
        self.current_date = current_date or datetime.now()
        self.phases = []
        self.total_days = 0

    def add_phase(self, name: str, days: int, number: int = None):
        """Add a phase to the timeline"""
        phase_number = number or len(self.phases) + 1

        self.phases.append({
            "number": phase_number,
            "name": name,
            "days": days,
            "start_day": self.total_days + 1,
            "end_day": self.total_days + days
        })
        self.total_days += days

    def calculate_dates(self) -> Dict:
        """Calculate actual calendar dates for each phase"""
        days_remaining = (self.deadline - self.current_date).days

        if days_remaining < self.total_days:
            logger.warning(f"⚠️  Timeline requires {self.total_days} days but only {days_remaining} days until deadline!")
            logger.warning(f"   Consider compressing phases or requesting deadline extension.")

        timeline = {
            "current_date": self.current_date.strftime("%Y-%m-%d"),
            "deadline": self.deadline.strftime("%Y-%m-%d"),
            "days_remaining": days_remaining,
            "days_required": self.total_days,
            "timeline_fits": days_remaining >= self.total_days,
            "phases": []
        }

        # Calculate dates working backward from deadline
        current_end = self.deadline

        for phase in reversed(self.phases):
            phase_start = current_end - timedelta(days=phase["days"])
            phase_end = current_end - timedelta(days=1)  # Last day of phase

            # Determine if phase is in past, current, or future
            current_date_obj = self.current_date.date() if isinstance(self.current_date, datetime) else self.current_date
            phase_end_date = phase_end.date() if isinstance(phase_end, datetime) else phase_end
            phase_start_date = phase_start.date() if isinstance(phase_start, datetime) else phase_start

            if phase_end_date < current_date_obj:
                status = "completed"
            elif phase_start_date <= current_date_obj <= phase_end_date:
                status = "current"
            else:
                status = "upcoming"

            timeline["phases"].insert(0, {
                "number": phase["number"],
                "name": phase["name"],
                "days": phase["days"],
                "start_date": phase_start.strftime("%Y-%m-%d"),
                "end_date": (current_end - timedelta(days=1)).strftime("%Y-%m-%d"),
                "start_day": phase["start_day"],
                "end_day": phase["end_day"],
                "status": status
            })

            current_end = phase_start

        return timeline

    def render_timeline_bar(self, width: int = 60) -> str:
        """Render ASCII timeline visualization"""
        timeline = self.calculate_dates()

        # Build the visualization
        lines = []
        lines.append("")
        lines.append("Timeline Snapshot")
        lines.append("=" * width)

        # Header with key dates
        lines.append(f"Today: {timeline['current_date']} | Deadline: {timeline['deadline']} | Days Remaining: {timeline['days_remaining']}")
        lines.append("")

        # Phase bars
        for phase in timeline["phases"]:
            # Calculate bar length proportional to days
            bar_length = int((phase["days"] / self.total_days) * (width - 25))
            bar_length = max(bar_length, 1)  # Minimum 1 char

            # Choose character based on status
            if phase["status"] == "completed":
                bar_char = "█"
            elif phase["status"] == "current":
                bar_char = "▓"
            else:
                bar_char = "░"

            bar = bar_char * bar_length
            padding = "░" * (width - 25 - bar_length)

            # Format line
            phase_label = f"Phase {phase['number']}: {phase['name'][:18]:<18}"
            days_label = f"({phase['days']}d)"

            lines.append(f"{phase_label} {days_label:>5} {bar}{padding}")

        lines.append("=" * width)
        lines.append("")

        # Phase details table
        lines.append("Phase Details")
        lines.append("-" * width)
        lines.append(f"{'Phase':<6} {'Name':<25} {'Days':<6} {'Start':<12} {'End':<12} {'Status':<10}")
        lines.append("-" * width)

        for phase in timeline["phases"]:
            lines.append(
                f"{phase['number']:<6} "
                f"{phase['name'][:24]:<25} "
                f"{phase['days']:<6} "
                f"{phase['start_date']:<12} "
                f"{phase['end_date']:<12} "
                f"{phase['status']:<10}"
            )

        lines.append("-" * width)
        lines.append("")

        # Urgency indicator
        if timeline["days_remaining"] <= 7:
            urgency = "🚨 CRITICAL - Less than 1 week remaining!"
        elif timeline["days_remaining"] <= 14:
            urgency = "⚠️  HIGH URGENCY - Less than 2 weeks remaining"
        elif timeline["days_remaining"] <= 21:
            urgency = "⏰ MODERATE - Less than 3 weeks remaining"
        else:
            urgency = "✅ ADEQUATE - More than 3 weeks available"

        lines.append(f"Urgency: {urgency}")
        lines.append("")

        return "\n".join(lines)

    def generate_phase_markdown(self, timeline: Dict) -> List[str]:
        """Generate markdown content for each phase with dates"""
        markdown_phases = []

        for phase in timeline["phases"]:
            # Progress bar (simple text-based)
            progress_pct = int((phase["start_day"] / self.total_days) * 100)
            progress_bar = "█" * (progress_pct // 10) + "░" * (10 - progress_pct // 10)

            phase_md = f"""## Phase {phase['number']}: {phase['name']}

**Duration**: {phase['days']} days (Days {phase['start_day']}-{phase['end_day']})
**Dates**: {phase['start_date']} to {phase['end_date']}
**Status**: {phase['status'].title()}
**Timeline Progress**: [{progress_bar}] {progress_pct}%

**Goal**: [PHASE_GOAL]

### Key Activities

- [ ] [ACTIVITY_1]
- [ ] [ACTIVITY_2]

### Quality Gate (Before Phase {phase['number'] + 1})

**Checkpoint**: `.claude/evaluation/outputs/checkpoints/phase{phase['number']}-checkpoint.yaml`
**Pass Criteria**:
- [ ] [CRITERION_1]: [THRESHOLD]
- [ ] [CRITERION_2]: [THRESHOLD]

**Gate Status**: Not Started

---
"""
            markdown_phases.append(phase_md)

        return markdown_phases


def parse_deadline(deadline_str: str) -> datetime:
    """Parse deadline string into datetime"""
    formats = [
        "%Y-%m-%d",           # 2026-02-26
        "%Y/%m/%d",           # 2026/02/26
        "%d/%m/%Y",           # 26/02/2026
        "%B %d, %Y",          # February 26, 2026
        "%d %B %Y",           # 26 February 2026
    ]

    for fmt in formats:
        try:
            return datetime.strptime(deadline_str, fmt)
        except ValueError:
            continue

    raise ValueError(f"Could not parse deadline: {deadline_str}. Use format YYYY-MM-DD")


def parse_phases(phases_str: str) -> List[Tuple[str, int]]:
    """Parse phases string into list of (name, days) tuples

    Format: "Analysis:3,Development:8,Review:3,Submit:1"
    """
    phases = []
    for phase_spec in phases_str.split(","):
        name, days = phase_spec.split(":")
        phases.append((name.strip(), int(days)))

    return phases


def main(args, current_date=None):
    """Main execution"""
    try:
        # Parse deadline
        deadline = parse_deadline(args.deadline)
        logger.info(f"Deadline: {deadline.strftime('%Y-%m-%d')}")

        # Parse phases
        phase_specs = parse_phases(args.phases)
        logger.info(f"Phases: {len(phase_specs)} phases totaling {sum(d for _, d in phase_specs)} days")

        # Create calculator
        calc = TimelineCalculator(deadline, current_date=current_date)

        # Add phases
        for i, (name, days) in enumerate(phase_specs, 1):
            calc.add_phase(name, days, number=i)

        # Calculate timeline
        timeline = calc.calculate_dates()

        # Render visualization
        if args.output:
            # Generate complete markdown with timeline
            with open(args.output, 'w') as f:
                f.write("# Proposal Roadmap\n\n")
                f.write(f"> Last Updated: {datetime.now().strftime('%Y-%m-%d')}\n")
                f.write(f"> Version: 1.0.0\n")
                f.write(f"> Status: Planning\n\n")

                # Add timeline visualization
                f.write(calc.render_timeline_bar())

                # Add phase details
                phase_sections = calc.generate_phase_markdown(timeline)
                f.write("\n".join(phase_sections))

            logger.info(f"✅ Roadmap written to {args.output}")

        else:
            # Print to console
            print(calc.render_timeline_bar())

        # Check if timeline fits
        if not timeline["timeline_fits"]:
            logger.warning("⚠️  Timeline compression needed!")
            return 1

        return 0

    except Exception as e:
        logger.error(f"❌ Timeline calculation failed: {e}")
        if args.verbose:
            raise
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Calculate proposal timeline with ASCII visualization",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Display timeline visualization
  python3 timeline-calculator.py --deadline "2026-02-26" --phases "Analysis:3,Development:8,Review:3,Submit:1"

  # Generate complete roadmap with timeline
  python3 timeline-calculator.py --deadline "2026-02-26" --phases "Analysis:3,Development:8,Review:3,Submit:1" --output roadmap.md

  # With custom current date (for testing)
  python3 timeline-calculator.py --deadline "2026-02-26" --phases "Analysis:3,Development:8,Review:3,Submit:1" --current-date "2026-02-11"
        """
    )

    parser.add_argument(
        "--deadline",
        required=True,
        help="Submission deadline (format: YYYY-MM-DD or 'February 26, 2026')"
    )
    parser.add_argument(
        "--phases",
        required=True,
        help="Phase specifications (format: 'Name:Days,Name:Days,...')"
    )
    parser.add_argument(
        "--current-date",
        help="Current date for calculation (default: today, format: YYYY-MM-DD)"
    )
    parser.add_argument(
        "--output",
        help="Output file path (default: print to console)"
    )
    parser.add_argument(
        "--business-days",
        action="store_true",
        help="Calculate using business days only (exclude weekends) - FUTURE"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging with stack traces"
    )

    args = parser.parse_args()

    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    # Parse current date if provided
    current_date = None
    if args.current_date:
        try:
            current_date = datetime.strptime(args.current_date, "%Y-%m-%d")
        except ValueError:
            logger.error(f"Invalid current-date format: {args.current_date}")
            exit(1)

    if args.business_days:
        logger.warning("⚠️  --business-days not yet implemented (using calendar days)")

    exit(main(args, current_date=current_date))
