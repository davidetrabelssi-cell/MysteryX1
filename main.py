"""
MYSTERY X
A lightweight cross-platform mystery-mission game built with Kivy.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import List, Optional

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label


APP_NAME = "MYSTERY X"
DEFAULT_TIME = 5
DEFAULT_DIFFICULTY = "easy"

DIFFICULTIES = {
    "easy": {"label": "Easy", "xp": 10},
    "medium": {"label": "Medium", "xp": 20},
    "hard": {"label": "Hard", "xp": 30},
}


@dataclass(frozen=True)
class Mission:
    text: str
    difficulty: str
    duration: int


MISSION_DATABASE: List[Mission] = [
    Mission("Find something blue near you.", "easy", 2),
    Mission("Find something circular around you.", "easy", 2),
    Mission("Find something you have not used today.", "easy", 2),
    Mission("Find something that starts with the letter M.", "easy", 2),
    Mission("Find the object that attracts your attention the most.", "easy", 2),

    Mission("Find something you have not used for a month.", "easy", 5),
    Mission("Find three objects with the same color.", "easy", 5),
    Mission("Find something old and inspect it carefully.", "easy", 5),
    Mission("Find something you completely forgot about.", "easy", 5),
    Mission("Rearrange five nearby objects in a better way.", "easy", 5),

    Mission("Organize a small area around you.", "easy", 10),
    Mission("Write down three things you learned today.", "easy", 10),
    Mission("Find a new use for an object you already have.", "easy", 10),
    Mission("Learn one interesting fact about a subject you like.", "easy", 10),

    Mission("Organize one small space completely.", "easy", 20),
    Mission("Learn something new for twenty minutes.", "easy", 20),
    Mission("Write down five ideas that could improve your day.", "easy", 20),

    Mission("Find something you normally would not notice.", "medium", 2),
    Mission("Choose a random object and invent a new name for it.", "medium", 2),
    Mission("Find an object that has more than one purpose.", "medium", 2),

    Mission("Find five different objects starting with the same letter.", "medium", 5),
    Mission("Choose an object and discover three facts about it.", "medium", 5),
    Mission("Create a better arrangement for five objects.", "medium", 5),
    Mission("Find something you completely forgot existed.", "medium", 5),

    Mission("Write a five-line story about an object near you.", "medium", 10),
    Mission("Think of three unusual uses for an ordinary object.", "medium", 10),
    Mission("Learn a small new skill.", "medium", 10),
    Mission("Write five ideas that could make your day better.", "medium", 10),

    Mission("Design a simple solution to a small everyday problem.", "medium", 20),
    Mission("Create a new app idea on paper.", "medium", 20),
    Mission("Learn something new and summarize it in five sentences.", "medium", 20),

    Mission("Find three objects that are completely different in shape.", "hard", 2),
    Mission("Choose one object and invent a completely new purpose for it.", "hard", 2),
    Mission("Find something you have never noticed before.", "hard", 2),

    Mission("Invent a new product using an object near you.", "hard", 5),
    Mission("Identify one everyday problem and create a solution.", "hard", 5),
    Mission("Write five original ideas for a small business.", "hard", 5),

    Mission("Choose a subject you know little about and learn something new.", "hard", 10),
    Mission("Design a completely new mobile application idea.", "hard", 10),
    Mission("Create a five-step plan for achieving a small goal.", "hard", 10),

    Mission("Design a complete small project: name, idea, audience and price.", "hard", 20),
    Mission("Choose a real problem and design a practical solution.", "hard", 20),
    Mission("Create a one-week personal improvement plan.", "hard", 20),
]


class MysteryXApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.selected_duration: int = DEFAULT_TIME
        self.selected_difficulty: str = DEFAULT_DIFFICULTY
        self.current_mission: Optional[Mission] = None
        self.previous_mission: Optional[Mission] = None
        self.remaining_seconds: int = 0

        self.total_xp: int = 0
        self.completed_missions: int = 0
        self.current_streak: int = 0

        self.timer_event = None
        self.root_layout: Optional[BoxLayout] = None
        self.timer_label: Optional[Label] = None

    def build(self):
        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(15),
        )
        self.show_home()
        return self.root_layout

    def clear_screen(self):
        self.stop_timer()
        if self.root_layout:
            self.root_layout.clear_widgets()

    def create_title(self, text: str, font_size: int = 30) -> Label:
        label = Label(
            text=text,
            font_size=dp(font_size),
            bold=True,
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(70),
        )
        label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        return label

    def create_label(self, text: str, font_size: int = 18) -> Label:
        label = Label(
            text=text,
            font_size=dp(font_size),
            halign="center",
            valign="middle",
        )
        label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        return label

    def create_button(self, text: str, callback, height: int = 55) -> Button:
        button = Button(
            text=text,
            font_size=dp(18),
            size_hint_y=None,
            height=dp(height),
        )
        button.bind(on_press=callback)
        return button

    def show_home(self, *args):
        self.clear_screen()

        self.root_layout.add_widget(self.create_title("MYSTERY X", 34))
        self.root_layout.add_widget(
            self.create_label("Turn your free time into a mystery mission.")
        )

        stats_text = (
            f"XP: {self.total_xp}\n"
            f"Streak: {self.current_streak}\n"
            f"Completed: {self.completed_missions}"
        )
        self.root_layout.add_widget(self.create_label(stats_text, 17))

        self.root_layout.add_widget(
            self.create_button("START MYSTERY", self.show_duration_selection)
        )
        self.root_layout.add_widget(
            self.create_button("STATISTICS", self.show_statistics)
        )
        self.root_layout.add_widget(
            self.create_button("ABOUT", self.show_about)
        )

    def show_duration_selection(self, *args):
        self.clear_screen()
        self.root_layout.add_widget(self.create_title("CHOOSE YOUR TIME", 28))

        grid = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint_y=None,
            height=dp(220),
        )

        for duration in (2, 5, 10, 20):
            button = Button(
                text=f"{duration} MIN",
                font_size=dp(18),
            )
            button.bind(
                on_press=lambda instance, value=duration:
                self.select_duration(value)
            )
            grid.add_widget(button)

        self.root_layout.add_widget(grid)
        self.root_layout.add_widget(
            self.create_button("BACK", self.show_home)
        )

    def select_duration(self, duration: int):
        self.selected_duration = duration
        self.show_difficulty_selection()

    def show_difficulty_selection(self, *args):
        self.clear_screen()
        self.root_layout.add_widget(self.create_title("CHOOSE DIFFICULTY", 28))
        self.root_layout.add_widget(
            self.create_label(
                f"Time: {self.selected_duration} minutes"
            )
        )

        for difficulty in ("easy", "medium", "hard"):
            difficulty_name = DIFFICULTIES[difficulty]["label"]
            self.root_layout.add_widget(
                self.create_button(
                    difficulty_name,
                    lambda instance, value=difficulty:
                    self.start_mission(value),
                )
            )

        self.root_layout.add_widget(
            self.create_button("BACK", self.show_duration_selection)
        )

    def get_available_missions(
        self,
        difficulty: str,
        duration: int,
    ) -> List[Mission]:
        return [
            mission
            for mission in MISSION_DATABASE
            if mission.difficulty == difficulty
            and mission.duration == duration
        ]

    def choose_mission(self) -> Optional[Mission]:
        missions = self.get_available_missions(
            self.selected_difficulty,
            self.selected_duration,
        )

        if not missions:
            return None

        available = [
            mission
            for mission in missions
            if mission != self.previous_mission
        ]

        return random.choice(available or missions)

    def start_mission(self, difficulty: str):
        self.selected_difficulty = difficulty
        mission = self.choose_mission()

        if mission is None:
            self.show_error("No missions are available for this selection.")
            return

        self.current_mission = mission
        self.previous_mission = mission
        self.remaining_seconds = mission.duration * 60

        self.show_mission_screen()
        self.start_timer()

    def show_mission_screen(self):
        self.clear_screen()
        self.root_layout.add_widget(self.create_title("MISSION", 32))

        difficulty_name = DIFFICULTIES[self.selected_difficulty]["label"]
        self.root_layout.add_widget(
            self.create_label(
                f"{difficulty_name} • {self.selected_duration} MIN",
                16,
            )
        )

        self.timer_label = self.create_label(
            self.format_time(self.remaining_seconds),
            34,
        )
        self.root_layout.add_widget(self.timer_label)

        self.root_layout.add_widget(
            self.create_label(self.current_mission.text, 22)
        )

        self.root_layout.add_widget(
            self.create_button(
                "MISSION COMPLETE",
                self.complete_mission,
                65,
            )
        )
        self.root_layout.add_widget(
            self.create_button("NEW MISSION", self.change_mission)
        )
        self.root_layout.add_widget(
            self.create_button("CANCEL", self.show_home)
        )

    def start_timer(self):
        self.stop_timer()
        self.timer_event = Clock.schedule_interval(
            self.update_timer,
            1,
        )

    def stop_timer(self):
        if self.timer_event is not None:
            self.timer_event.cancel()
            self.timer_event = None

    def update_timer(self, _dt):
        self.remaining_seconds -= 1

        if self.timer_label is not None:
            self.timer_label.text = self.format_time(
                self.remaining_seconds
            )

        if self.remaining_seconds <= 0:
            self.stop_timer()
            self.show_time_expired()

    @staticmethod
    def format_time(seconds: int) -> str:
        seconds = max(seconds, 0)
        minutes = seconds // 60
        remaining = seconds % 60
        return f"{minutes:02d}:{remaining:02d}"

    def change_mission(self, *args):
        self.stop_timer()
        mission = self.choose_mission()

        if mission is None:
            self.show_error("No other mission is available.")
            return

        self.current_mission = mission
        self.previous_mission = mission
        self.remaining_seconds = mission.duration * 60

        self.show_mission_screen()
        self.start_timer()

    def retry_current_mission(self, *args):
        if self.current_mission is None:
            self.show_home()
            return

        self.remaining_seconds = self.current_mission.duration * 60
        self.show_mission_screen()
        self.start_timer()

    def complete_mission(self, *args):
        self.stop_timer()

        if self.current_mission is None:
            return

        xp_reward = DIFFICULTIES[self.selected_difficulty]["xp"]

        self.total_xp += xp_reward
        self.completed_missions += 1
        self.current_streak += 1
        self.current_mission = None

        self.show_reward_screen(xp_reward)

    def fail_mission(self, *args):
        self.stop_timer()
        self.current_streak = 0
        self.current_mission = None
        self.show_home()

    def show_time_expired(self):
        self.clear_screen()

        self.root_layout.add_widget(
            self.create_title("TIME'S UP!", 30)
        )
        self.root_layout.add_widget(
            self.create_label("Did you complete your mission?")
        )

        self.root_layout.add_widget(
            self.create_button("YES, I DID", self.complete_mission)
        )
        self.root_layout.add_widget(
            self.create_button("NO, I DIDN'T", self.fail_mission)
        )
        self.root_layout.add_widget(
            self.create_button("TRY AGAIN", self.retry_current_mission)
        )
        self.root_layout.add_widget(
            self.create_button("HOME", self.show_home)
        )

    def show_reward_screen(self, xp_reward: int):
        self.clear_screen()

        self.root_layout.add_widget(
            self.create_title("MISSION COMPLETE!", 28)
        )

        reward_text = (
            f"+{xp_reward} XP\n\n"
            f"Total XP: {self.total_xp}\n"
            f"Streak: {self.current_streak}\n"
            f"Completed: {self.completed_missions}"
        )

        self.root_layout.add_widget(
            self.create_label(reward_text, 20)
        )

        self.root_layout.add_widget(
            self.create_button(
                "NEW MISSION",
                self.show_duration_selection,
            )
        )
        self.root_layout.add_widget(
            self.create_button("HOME", self.show_home)
        )

    def show_statistics(self, *args):
        self.clear_screen()

        self.root_layout.add_widget(
            self.create_title("STATISTICS", 30)
        )

        statistics = (
            f"Total XP: {self.total_xp}\n\n"
            f"Current Streak: {self.current_streak}\n\n"
            f"Completed Missions: {self.completed_missions}"
        )

        self.root_layout.add_widget(
            self.create_label(statistics, 20)
        )
        self.root_layout.add_widget(
            self.create_button("BACK", self.show_home)
        )

    def show_about(self, *args):
        self.clear_screen()

        self.root_layout.add_widget(
            self.create_title("MYSTERY X", 30)
        )

        description = (
            "MYSTERY X transforms your free time "
            "into short mystery missions.\n\n"
            "Choose your time and difficulty, "
            "discover your mission, complete it "
            "and earn XP."
        )

        self.root_layout.add_widget(
            self.create_label(description, 18)
        )
        self.root_layout.add_widget(
            self.create_button("BACK", self.show_home)
        )

    def show_error(self, message: str):
        self.clear_screen()

        self.root_layout.add_widget(
            self.create_title("ERROR", 28)
        )
        self.root_layout.add_widget(
            self.create_label(message)
        )
        self.root_layout.add_widget(
            self.create_button("HOME", self.show_home)
        )

    def on_stop(self):
        self.stop_timer()


if __name__ == "__main__":
    MysteryXApp().run()
