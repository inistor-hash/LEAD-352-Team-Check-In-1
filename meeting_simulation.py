"""
Team meeting simulation for a startup product decision.

This script simulates a discussion among five team members about whether to
launch a budgeting app feature before an investor meeting or delay the release.
It prints the transcript and saves it to transcript.txt.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Agent:
    """Represents a meeting participant with a role, traits, and objective."""

    name: str
    role: str
    traits: str
    goal: str


def build_agents() -> List[Agent]:
    """Create the five agents described in the scenario."""
    return [
        Agent(
            name="Maya",
            role="Product Manager",
            traits="strategic, deadline-focused, decisive",
            goal="Launch before the investor meeting to show progress.",
        ),
        Agent(
            name="Ethan",
            role="Software Developer",
            traits="analytical, cautious, detail-oriented",
            goal="Delay launch if the feature is not technically stable.",
        ),
        Agent(
            name="Sofia",
            role="UX Designer",
            traits="creative, user-focused, perfectionistic",
            goal="Get more time to improve the user experience.",
        ),
        Agent(
            name="Jordan",
            role="Marketing Lead",
            traits="persuasive, optimistic, results-driven",
            goal="Launch early to build excitement and impress investors.",
        ),
        Agent(
            name="Alex",
            role="Data Analyst",
            traits="logical, objective, evidence-driven",
            goal="Use user data and market trends to guide the decision.",
        ),
    ]


def simulate_meeting(agents: List[Agent]) -> List[str]:
    """
    Build a realistic transcript where each agent speaks multiple times,
    disagreements appear, and the team reaches a compromise.
    """
    intro = [
        "Team Meeting: Budgeting Feature Release Decision",
        "------------------------------------------------",
        "Maya (Product Manager): Thanks for joining. We need a final decision today: launch before next week's investor meeting or delay for improvements.",
        "Maya (Product Manager): My priority is showing momentum to investors. A visible release could strengthen our story.",
        "Ethan (Software Developer): I understand the deadline, but current crash logs show edge-case failures in account sync. Shipping now risks instability.",
        "Sofia (UX Designer): From user testing, people are confused by the category setup flow. If we launch this version, first impressions may be negative.",
        "Jordan (Marketing Lead): We can still win with a focused launch. Early release gives us buzz, social proof, and a stronger investor narrative.",
        "Alex (Data Analyst): Looking at our beta cohort, retention drops 18% when onboarding takes longer than three minutes. Current flow averages four and a half.",
        "Maya (Product Manager): I hear quality concerns, but a delay without a concrete plan also hurts confidence. We need a path that shows execution.",
        "Ethan (Software Developer): A full public launch in this state is risky. If sync fails during demos, the investor meeting could backfire.",
        "Jordan (Marketing Lead): Waiting too long also has a cost. Competitors are announcing similar budgeting tools this quarter.",
        "Sofia (UX Designer): I disagree with launching broadly now. We can move faster if we reduce scope and polish key screens first.",
        "Alex (Data Analyst): Data supports Sofia's point. Users care most about quick setup and clear spending insights; advanced automation is rarely used in week one.",
        "Maya (Product Manager): So you're suggesting we trim scope? If we can protect quality and still show progress, I'm open to it.",
        "Ethan (Software Developer): Yes. I can stabilize sync and error handling in five days if we cut auto-categorization from this release.",
        "Sofia (UX Designer): I can redesign onboarding copy and simplify category selection by Friday. That should reduce confusion significantly.",
        "Jordan (Marketing Lead): If we do a limited launch, I can position it as an exclusive early-access release and still generate excitement.",
        "Alex (Data Analyst): We should define guardrails: launch only if crash-free sessions are above 99.5% and onboarding completion is above 75% in the pilot.",
        "Maya (Product Manager): Good. Here's a compromise: we launch a limited beta before the investor meeting, not a full public release.",
        "Maya (Product Manager): We present it to investors as a measured rollout with clear quality thresholds and a two-week path to public launch.",
        "Ethan (Software Developer): I can commit to that. Limited beta lowers technical risk while we finish core fixes.",
        "Sofia (UX Designer): Agreed. I get enough time to improve critical UX before larger exposure.",
        "Jordan (Marketing Lead): Works for me. We still get momentum and a credible story for investor confidence.",
        "Alex (Data Analyst): I'll monitor the pilot metrics daily and report go/no-go recommendations for public release.",
        "Maya (Product Manager): Decision made: limited beta launch before the investor meeting, full launch after metrics and fixes meet targets.",
    ]

    # Optional metadata section provides role context for readers of transcript.txt.
    metadata = ["", "Participants:"]
    for agent in agents:
        metadata.append(
            f"- {agent.name} ({agent.role}) | Traits: {agent.traits} | Goal: {agent.goal}"
        )

    return intro + metadata


def save_transcript(lines: List[str], output_file: str = "transcript.txt") -> None:
    """Write transcript lines to disk, one line per entry."""
    with open(output_file, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


def print_transcript(lines: List[str]) -> None:
    """Print the transcript to stdout in a readable format."""
    print("\n".join(lines))


def main() -> None:
    """Run the complete simulation workflow."""
    agents = build_agents()
    transcript = simulate_meeting(agents)
    print_transcript(transcript)
    save_transcript(transcript, "transcript.txt")


if __name__ == "__main__":
    main()
