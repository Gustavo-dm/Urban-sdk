from datetime import time

PERIODS = {
    1: ("Overnight", time(0, 0), time(3, 59)),
    2: ("Early Morning", time(4, 0), time(6, 59)),
    3:("AM Peak", time(7, 0), time(9, 59)),
    4:("Midday", time(10, 0), time(12,59)),
    5:("Early Afternoon", time(13, 0), time(15, 59)),
    6:("PM Peak", time(16, 0), time(18, 59)),
    7:("Evening", time(19, 0), time(21, 59))
}

def get_period_id(dt:time) -> int:
    t = dt.time()
    for period_id, (name, start, end) in PERIODS.items():
        if start <= dt <= end:
            return period_id
    return None