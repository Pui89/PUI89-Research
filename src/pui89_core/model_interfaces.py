"""Model interface contracts; no model weights or third-party code are loaded."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol


@dataclass(frozen=True)
class ModelArtifact:
    name: str
    version: str
    artifact_uri: str | None = None
    code_license_verified: bool = False
    weights_license_verified: bool = False
    commercial_use_approved: bool = False
    provenance_verified: bool = False
    runtime_budget_verified: bool = False

    @property
    def eligible_to_load(self) -> bool:
        return all((
            self.code_license_verified,
            self.weights_license_verified,
            self.commercial_use_approved,
            self.provenance_verified,
            self.runtime_budget_verified,
        ))


def require_model_clearance(artifact: ModelArtifact) -> None:
    """Fail closed until exact code, weights, rights and runtime are approved."""
    if not artifact.eligible_to_load:
        raise PermissionError(
            f"Model {artifact.name}@{artifact.version} is not cleared: "
            "verify code/weight licenses, commercial rights, provenance and runtime."
        )


class PerceptionModel(Protocol):
    def predict(self, inputs: Mapping[str, Any]) -> Mapping[str, Any]: ...


class ActionRecognitionModel(Protocol):
    def recognize(self, sequence: Mapping[str, Any]) -> Mapping[str, Any]: ...


class RobotPolicyModel(Protocol):
    """Returns a proposal only; callers must never connect it directly to actuators."""

    def propose(self, observation: Mapping[str, Any]) -> Mapping[str, Any]: ...


@dataclass(frozen=True)
class ActionProposal:
    action: str
    source_model: str
    confidence: float | None = None
    requires_human_confirmation: bool = True

    def __post_init__(self) -> None:
        if not self.action.strip() or not self.source_model.strip():
            raise ValueError("action and source_model must be non-empty")
        if self.confidence is not None and not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
