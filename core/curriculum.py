from __future__ import annotations

from dataclasses import dataclass
from math import ceil
from typing import Any
import os
import re

import requests


@dataclass
class CurriculumInput:
    skill: str
    education_level: str
    semesters: int
    weekly_hours: int
    industry_focus: str


class GraniteClient:
    def __init__(self, base_url: str | None = None, model: str | None = None) -> None:
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = model or os.getenv("OLLAMA_MODEL", "granite:3.3-2b")

    def generate(self, prompt: str) -> str:
        response = requests.post(
            f"{self.base_url}/api/generate",
            json={"model": self.model, "prompt": prompt, "stream": False},
            timeout=25,
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()


def _safe_lines(raw: str, fallback_prefix: str, count: int) -> list[str]:
    if not raw:
        return [f"{fallback_prefix} {i+1}" for i in range(count)]
    lines = [re.sub(r"^[-*\d.\s]+", "", line).strip() for line in raw.splitlines()]
    lines = [line for line in lines if line]
    if len(lines) >= count:
        return lines[:count]
    while len(lines) < count:
        lines.append(f"{fallback_prefix} {len(lines)+1}")
    return lines


def _default_course_name(skill: str, semester: int, index: int) -> str:
    return f"{skill.title()} Foundations S{semester}-C{index}"


def generate_curriculum(data: CurriculumInput, llm: GraniteClient | None = None) -> dict[str, Any]:
    llm = llm or GraniteClient()
    total_courses = data.semesters * 3
    credits_per_course = 4

    course_names_prompt = (
        "Create a concise list of "
        f"{total_courses} course titles for a {data.education_level} program in {data.skill}. "
        f"Focus on {data.industry_focus}. Return one title per line with no numbering."
    )

    try:
        course_names = _safe_lines(llm.generate(course_names_prompt), "Course", total_courses)
    except Exception:
        course_names = [
            _default_course_name(data.skill, (i // 3) + 1, (i % 3) + 1)
            for i in range(total_courses)
        ]

    semester_plan: list[dict[str, Any]] = []
    course_cursor = 0

    for sem in range(1, data.semesters + 1):
        sem_courses: list[dict[str, Any]] = []
        for _ in range(3):
            course_name = course_names[course_cursor]
            topics_prompt = (
                f"Give 6 short learning topics for '{course_name}' in {data.skill}, "
                "one per line, no numbering."
            )
            desc_prompt = (
                f"Write a 2-sentence course description for '{course_name}' for {data.education_level} students."
            )
            try:
                topics = _safe_lines(llm.generate(topics_prompt), "Topic", 6)
                description = llm.generate(desc_prompt) or f"Covers core concepts in {course_name}."
            except Exception:
                topics = [f"{data.skill.title()} Topic {i+1}" for i in range(6)]
                description = f"Practical and theory-driven exploration of {course_name}."

            sem_courses.append(
                {
                    "name": course_name,
                    "credits": credits_per_course,
                    "description": description,
                    "topics": topics,
                }
            )
            course_cursor += 1

        total_semester_hours = ceil((len(sem_courses) * credits_per_course * 15) / 16)
        semester_plan.append(
            {
                "semester": sem,
                "weekly_hours_suggestion": min(max(data.weekly_hours - 2 + sem, 10), 35),
                "total_semester_hours": total_semester_hours,
                "courses": sem_courses,
            }
        )

    return {
        "program_title": f"{data.skill.title()} Curriculum ({data.education_level})",
        "industry_focus": data.industry_focus,
        "duration": f"{data.semesters} semesters",
        "weekly_hours": data.weekly_hours,
        "capstone_guidelines": [
            "Define an industry-relevant problem statement.",
            "Build a deployable prototype with documentation.",
            "Present measurable outcomes and future enhancements.",
        ],
        "semesters": semester_plan,
    }
