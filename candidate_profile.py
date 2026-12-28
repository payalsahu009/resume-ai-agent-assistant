"""Define the candidate profile shown for review before job matching."""

from dataclasses import dataclass, field


REVIEW_PROMPT = (
    "Does this capture your background? "
    "You can correct anything or add details before we continue."
)


@dataclass
class CandidateProfile:
    """An editable resume summary. Empty fields mean no details were listed."""

    name: str | None = None
    education: list[str] = field(default_factory=list)
    skills: list[str] = field(default_factory=list)
    work_and_internships: list[str] = field(default_factory=list)
    projects: list[str] = field(default_factory=list)
