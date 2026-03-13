from .week1 import WEEK_1
from .week2 import WEEK_2
from .week3 import WEEK_3
from .week4 import WEEK_4
from .week5 import WEEK_5
from .week6 import WEEK_6
from .week7 import WEEK_7
from .week8 import WEEK_8
from .starter_bank import LESSON_STARTERS


CURRICULUM = WEEK_1 + WEEK_2 + WEEK_3 + WEEK_4 + WEEK_5 + WEEK_6 + WEEK_7 + WEEK_8
for lesson in CURRICULUM:
    starter_meta = LESSON_STARTERS.get(lesson["day"], {})
    if starter_meta:
        lesson.update(starter_meta)
TOTAL_DAYS = len(CURRICULUM)
