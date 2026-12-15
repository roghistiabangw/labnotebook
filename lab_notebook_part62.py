# === Stage 62: Профили пользователей ===
# Project: LabNotebook
from dataclasses import dataclass, field
from datetime import date


@dataclass
class UserProfile:
    username: str
    first_name: str = ""
    last_name: str = ""
    role: str = "user"
    notes: str = ""
    experiments_done: list = field(default_factory=list)


@dataclass
class Session:
    active_profile_id: str = ""
    profiles: dict = field(default_factory=dict)
    current: UserProfile | None = field(default_factory=lambda: None)

    def add_profile(self, profile: UserProfile) -> "Session":
        self.profiles[profile.username] = profile
        return self

    def set_active(self, username: str) -> "Session":
        if username not in self.profiles:
            raise KeyError(f"Profile {username!r} is not registered")
        self.active_profile_id = username
        self.current = self.profiles[username]
        return self

    def switch_to_new(self, username: str, first_name: str = "",
                      last_name: str = "", role: str = "user") -> "Session":
        profile = UserProfile(username=username, first_name=first_name,
                              last_name=last_name, role=role)
        self.profiles[username] = profile
        self.set_active(username)
        return self

    @property
    def active_profile(self) -> UserProfile | None:
        if self.current is not None:
            return self.current
        if self.active_profile_id and self.active_profile_id in self.profiles:
            self.current = self.profiles[self.active_profile_id]
            return self.current
        return None

    def list_profiles(self) -> list:
        return [
            p for p in self.profiles.values()
            if p.username != self.active_profile_id
        ]

    def record_experiment(self, experiment_id: str) -> "Session":
        if self.active_profile is None:
            return self
        self.active_profile.experiments_done.append(experiment_id)
        return self

    def build_context(self) -> dict:
        if self.active_profile is None:
            return {"active": None, "available": [], "active_id": None}
        return {
            "active": self.active_profile,
            "available": self.list_profiles(),
            "active_id": self.active_profile_id,
        }
