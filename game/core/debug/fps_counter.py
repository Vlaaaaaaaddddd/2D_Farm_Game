from collections import deque

class FpsCounter:
    def __init__(self, maxlen: int = 60):
        self._frame_times = deque(maxlen=maxlen)
    def update(self, dt: float):
        if dt > 0:
            self._frame_times.append(dt)
    @property
    def fps(self) -> float:
        if not self._frame_times:
            return 0.0
        return len(self._frame_times) / sum(self._frame_times)

