"""
profile_builder.py

Purpose
-------
Convert extracted resume dictionary into strongly typed
Python dataclass objects.

This module does NOT call the LLM.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any


# ==========================================================
# Project
# ==========================================================

@dataclass
class Project:
    name: str = ""
    description: str = ""
    technologies: List[str] = field(default_factory=list)


# ==========================================================
# Experience
# ==========================================================

@dataclass
class Experience:
    company: str = ""
    role: str = ""
    duration: str = ""


# ==========================================================
# Education
# ==========================================================

@dataclass
class Education:
    degree: str = ""
    college: str = ""
    year: str = ""


# ==========================================================
# Candidate Profile
# ==========================================================

@dataclass
class CandidateProfile:

    name: str = ""
    email: str = ""
    phone: str = ""

    skills: List[str] = field(default_factory=list)

    projects: List[Project] = field(default_factory=list)

    experience: List[Experience] = field(default_factory=list)

    education: List[Education] = field(default_factory=list)


# ==========================================================
# Profile Builder
# ==========================================================

class ProfileBuilder:
    """
    Converts extracted dictionary into CandidateProfile.
    """

    @staticmethod
    def build(data: Dict[str, Any]) -> CandidateProfile:

        projects = [
            Project(
                name=item.get("name", ""),
                description=item.get("description", ""),
                technologies=item.get("technologies", [])
            )
            for item in data.get("projects", [])
        ]

        experience = [
            Experience(
                company=item.get("company", ""),
                role=item.get("role", ""),
                duration=item.get("duration", "")
            )
            for item in data.get("experience", [])
        ]

        education = [
            Education(
                degree=item.get("degree", ""),
                college=item.get("college", ""),
                year=item.get("year", "")
            )
            for item in data.get("education", [])
        ]

        profile = CandidateProfile(

            name=data.get("name", ""),

            email=data.get("email", ""),

            phone=data.get("phone", ""),

            skills=data.get("skills", []),

            projects=projects,

            experience=experience,

            education=education,
        )

        return profile