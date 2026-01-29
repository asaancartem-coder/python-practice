from datetime import datetime, timedelta

class Lecture:
    def __init__(self, topic, start, duration):
        self.topic = topic
        self.start = datetime.strptime(start, '%H:%M')
        h, m = map(int, duration.split(':'))
        self.duration = timedelta(hours=h, minutes=m)

class Conference:
    def __init__(self):
        self.lectures = []

    def add(self, a):
        for x in self.lectures:
            a_start = a.start
            a_end = a.start + a.duration
            x_start = x.start
            x_end = x.start + x.duration
            if a_start < x_end and a_end > x_start:
                raise ValueError('Провести выступление в это время невозможно')
        self.lectures.append(a)

    def total(self):
        total_duration = sum(map(lambda x: x.duration, self.lectures), timedelta())
        return self._format_timedelta(total_duration)

    def longest_lecture(self):
        longest = max(self.lectures, key=lambda x: x.duration)
        return self._format_timedelta(longest.duration)

    def longest_break(self):
        times = sorted([(x.start, x.start + x.duration) for x in self.lectures])
        breaks = []
        for (_, end1), (start2, _) in zip(times, times[1:]):
            breaks.append(start2 - end1)
        return self._format_timedelta(max(breaks)) if len(breaks) != 0 else '00:00'

    def _format_timedelta(self, td):
        total_seconds = int(td.total_seconds())
        hours, remainder = divmod(total_seconds, 3600)
        minutes = remainder // 60
        return f'{hours:02}:{minutes:02}'

