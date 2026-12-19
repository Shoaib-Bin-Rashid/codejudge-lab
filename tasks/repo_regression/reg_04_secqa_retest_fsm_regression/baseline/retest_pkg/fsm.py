from __future__ import annotations
from dataclasses import dataclass, field

@dataclass
class FindingState:
    finding_id: str
    status: str = 'OPEN'
    regression_events: int = 0
    history: list[str] = field(default_factory=list)

def apply_retest(state: FindingState, still_vulnerable: bool) -> FindingState:
    if state.status == 'FIXED':
        # BUG: treats FIXED as terminal, ignoring reintroduced vulnerability
        return state
    next_status = 'STILL_VULNERABLE' if still_vulnerable else 'FIXED'
    state.status = next_status
    state.history.append(next_status)
    return state
