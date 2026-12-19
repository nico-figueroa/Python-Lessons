"""Stage definitions for A Token's Journey."""

from dataclasses import dataclass

from ai_concepts import STAGE_DATA
from challenges import Challenge


@dataclass
class Level:
    """Bundle one narrative, lesson, and challenge for a game stage."""

    stage_id: str
    title: str
    name: str
    accent: str
    narrative: str
    analogy: str
    technical: str
    learned: str
    challenge: Challenge


def build_levels(challenges):
    """Combine the educational records with challenges in stage order."""
    levels = []
    for data, challenge in zip(STAGE_DATA, challenges):
        levels.append(
            Level(
                stage_id=data["id"],
                title=data["title"],
                name=data["name"],
                accent=data["accent"],
                narrative=data["narrative"],
                analogy=data["analogy"],
                technical=data["technical"],
                learned=data["learned"],
                challenge=challenge,
            )
        )
    return levels
