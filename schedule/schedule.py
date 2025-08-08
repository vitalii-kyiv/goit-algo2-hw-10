from dataclasses import dataclass, field
from typing import Set, List, Optional

@dataclass(order=True)
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str] = field(compare=False, default_factory=set)
    assigned_subjects: Set[str] = field(compare=False, default_factory=set)

    def __post_init__(self):
        self.can_teach_subjects = set(self.can_teach_subjects)

def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> Optional[List[Teacher]]:
    uncovered = set(subjects)
    chosen: List[Teacher] = []
    remaining = teachers[:]  

    while uncovered:
        best = None
        best_gain = 0

        for t in remaining:
            gain_set = t.can_teach_subjects & uncovered
            gain = len(gain_set)
            if gain == 0:
                continue
            if best is None:
                best, best_gain, best_gain_set = t, gain, gain_set
            else:
                if gain > best_gain or (gain == best_gain and t.age < best.age):
                    best, best_gain, best_gain_set = t, gain, gain_set

        if best is None:
            return None

        best.assigned_subjects = set(best_gain_set)
        uncovered -= best.assigned_subjects
        chosen.append(best)
        remaining.remove(best)

    return chosen


if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in sorted(schedule, key=lambda t: (t.last_name, t.first_name)):
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
