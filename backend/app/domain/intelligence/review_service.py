from typing import Dict, List

class ReviewSchedulerService:
    INTERVALS = [1, 3, 7, 14, 30]

    @staticmethod
    def calculate_next_interval(current_index: int, score: float) -> int:
        """
        score < 50 -> interval_index = 0
        50 <= score < 80 -> interval_index = max(0, current_index - 1)
        score >= 80 -> interval_index = min(max_index, current_index + 1)
        """
        max_idx = len(ReviewSchedulerService.INTERVALS) - 1
        if score < 50.0:
            return 0
        elif score < 80.0:
            return max(0, current_index - 1)
        else:
            return min(max_idx, current_index + 1)

    @staticmethod
    def get_interval_days(index: int) -> int:
        idx = max(0, min(index, len(ReviewSchedulerService.INTERVALS) - 1))
        return ReviewSchedulerService.INTERVALS[idx]
