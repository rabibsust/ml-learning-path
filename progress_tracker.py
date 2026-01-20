#!/usr/bin/env python3
"""
Interactive Progress Tracker for ML Learning Path
Run this to track your progress through the curriculum.
"""

import json
import os
from pathlib import Path
from datetime import datetime

PROGRESS_FILE = Path(__file__).parent / ".progress.json"

CURRICULUM = {
    "week1": {
        "name": "Week 1: Python Basics I",
        "topics": [
            "python-basics/lessons/01_variables_and_types.py",
            "python-basics/lessons/02_control_flow.py",
            "python-basics/lessons/03_functions.py",
            "python-basics/exercises/basics_exercises.py",
            "command-line/lessons/01_navigation.md",
        ]
    },
    "week2": {
        "name": "Week 2: Python Basics II & CLI",
        "topics": [
            "python-basics/lessons/04_data_structures.py",
            "python-basics/lessons/05_file_io.py",
            "python-basics/projects/project_data_analyzer.py",
            "command-line/lessons/02_file_operations.md",
            "command-line/exercises/cli_challenges.sh",
        ]
    },
    "week3": {
        "name": "Week 3: Advanced Python I",
        "topics": [
            "python-advanced/lessons/01_classes_oop.py",
            "python-advanced/lessons/02_decorators.py",
            "python-advanced/exercises/oop_exercises.py",
            "git-mastery/lessons/01_git_basics.md",
        ]
    },
    "week4": {
        "name": "Week 4: Advanced Python II & Git",
        "topics": [
            "python-advanced/lessons/03_memory_management.py",
            "python-advanced/lessons/04_generators_iterators.py",
            "python-advanced/projects/project_decorator_library.py",
            "git-mastery/lessons/02_branching_merging.md",
            "git-mastery/lessons/03_collaboration.md",
        ]
    },
    "week5": {
        "name": "Week 5: Linear Algebra",
        "topics": [
            "math-foundations/linear-algebra/01_vectors.py",
            "math-foundations/linear-algebra/02_matrices.py",
            "math-foundations/linear-algebra/03_transformations.py",
            "math-foundations/linear-algebra/exercises.py",
        ]
    },
    "week6": {
        "name": "Week 6: Calculus & Statistics",
        "topics": [
            "math-foundations/calculus/01_derivatives.py",
            "math-foundations/calculus/02_chain_rule_gradients.py",
            "math-foundations/statistics/01_descriptive_stats.py",
            "math-foundations/statistics/02_probability.py",
        ]
    },
    "week7": {
        "name": "Week 7: ML Foundations",
        "topics": [
            "ml-basics/lessons/01_ml_overview.py",
            "ml-basics/lessons/02_linear_regression.py",
            "ml-basics/lessons/03_gradient_descent.py",
            "ml-basics/exercises/ml_exercises.py",
        ]
    },
    "week8": {
        "name": "Week 8: Neural Networks",
        "topics": [
            "ml-basics/lessons/04_neural_network_basics.py",
            "ml-basics/lessons/05_backpropagation.py",
            "ml-basics/projects/project_neural_network.py",
            "ml-basics/projects/final_project.py",
        ]
    }
}

def load_progress():
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {"completed": [], "started": None, "notes": {}}

def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2)

def display_menu():
    print("\n" + "="*60)
    print("       ML LEARNING PATH - PROGRESS TRACKER")
    print("="*60)
    print("\n[1] View Progress Overview")
    print("[2] Mark Topic Complete")
    print("[3] View Week Details")
    print("[4] Start Interactive Lesson")
    print("[5] Reset Progress")
    print("[6] Exit")
    print()

def view_progress(progress):
    print("\n" + "-"*60)
    print("PROGRESS OVERVIEW")
    print("-"*60)

    total_topics = sum(len(week["topics"]) for week in CURRICULUM.values())
    completed = len(progress["completed"])
    percentage = (completed / total_topics) * 100 if total_topics > 0 else 0

    # Progress bar
    bar_width = 40
    filled = int(bar_width * percentage / 100)
    bar = "█" * filled + "░" * (bar_width - filled)
    print(f"\nOverall: [{bar}] {percentage:.1f}%")
    print(f"Completed: {completed}/{total_topics} topics\n")

    for week_key, week_data in CURRICULUM.items():
        week_topics = week_data["topics"]
        week_completed = sum(1 for t in week_topics if t in progress["completed"])
        status = "✓" if week_completed == len(week_topics) else "○"
        print(f"  {status} {week_data['name']}: {week_completed}/{len(week_topics)}")

def mark_complete(progress):
    print("\nSelect week:")
    weeks = list(CURRICULUM.keys())
    for i, week_key in enumerate(weeks, 1):
        print(f"  [{i}] {CURRICULUM[week_key]['name']}")

    try:
        week_choice = int(input("\nWeek number: ")) - 1
        if 0 <= week_choice < len(weeks):
            week_key = weeks[week_choice]
            topics = CURRICULUM[week_key]["topics"]

            print(f"\nTopics in {CURRICULUM[week_key]['name']}:")
            for i, topic in enumerate(topics, 1):
                status = "✓" if topic in progress["completed"] else "○"
                print(f"  [{i}] {status} {topic}")

            topic_choice = int(input("\nTopic number to toggle: ")) - 1
            if 0 <= topic_choice < len(topics):
                topic = topics[topic_choice]
                if topic in progress["completed"]:
                    progress["completed"].remove(topic)
                    print(f"\n✗ Unmarked: {topic}")
                else:
                    progress["completed"].append(topic)
                    print(f"\n✓ Completed: {topic}")
                save_progress(progress)
    except (ValueError, IndexError):
        print("Invalid selection")

def view_week_details(progress):
    print("\nSelect week to view:")
    weeks = list(CURRICULUM.keys())
    for i, week_key in enumerate(weeks, 1):
        print(f"  [{i}] {CURRICULUM[week_key]['name']}")

    try:
        choice = int(input("\nWeek number: ")) - 1
        if 0 <= choice < len(weeks):
            week_key = weeks[choice]
            week = CURRICULUM[week_key]

            print(f"\n{'='*60}")
            print(f"{week['name']}")
            print("="*60)

            for topic in week["topics"]:
                status = "✓ DONE" if topic in progress["completed"] else "○ TODO"
                print(f"\n  [{status}] {topic}")

                # Try to show file description
                topic_path = Path(__file__).parent / topic
                if topic_path.exists():
                    print(f"      → Run: python3 {topic}")
    except (ValueError, IndexError):
        print("Invalid selection")

def start_lesson():
    print("\nSelect week:")
    weeks = list(CURRICULUM.keys())
    for i, week_key in enumerate(weeks, 1):
        print(f"  [{i}] {CURRICULUM[week_key]['name']}")

    try:
        week_choice = int(input("\nWeek number: ")) - 1
        if 0 <= week_choice < len(weeks):
            week_key = weeks[week_choice]
            topics = CURRICULUM[week_key]["topics"]

            print(f"\nTopics:")
            for i, topic in enumerate(topics, 1):
                print(f"  [{i}] {topic}")

            topic_choice = int(input("\nTopic number: ")) - 1
            if 0 <= topic_choice < len(topics):
                topic = topics[topic_choice]
                topic_path = Path(__file__).parent / topic

                if topic_path.exists():
                    if topic.endswith('.py'):
                        print(f"\nLaunching: python3 {topic_path}")
                        os.system(f"python3 {topic_path}")
                    else:
                        print(f"\nOpening: {topic_path}")
                        with open(topic_path) as f:
                            print(f.read())
                else:
                    print(f"\nFile not found: {topic_path}")
                    print("This lesson may not be created yet.")
    except (ValueError, IndexError):
        print("Invalid selection")

def main():
    progress = load_progress()

    if not progress.get("started"):
        progress["started"] = datetime.now().isoformat()
        save_progress(progress)
        print("\n🎯 Welcome to your ML Learning Journey!")
        print("   Your progress will be tracked automatically.")

    while True:
        display_menu()
        choice = input("Select option: ").strip()

        if choice == "1":
            view_progress(progress)
        elif choice == "2":
            mark_complete(progress)
        elif choice == "3":
            view_week_details(progress)
        elif choice == "4":
            start_lesson()
        elif choice == "5":
            confirm = input("Reset all progress? (yes/no): ")
            if confirm.lower() == "yes":
                progress = {"completed": [], "started": datetime.now().isoformat(), "notes": {}}
                save_progress(progress)
                print("Progress reset!")
        elif choice == "6":
            print("\nGood luck with your learning! 🚀\n")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
