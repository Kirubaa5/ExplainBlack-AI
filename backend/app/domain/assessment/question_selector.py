from typing import List, Dict

class QuestionSelectionService:
    @staticmethod
    def select_next_concept(concept_states: List[Dict]) -> str:
        """
        Selects the highest priority concept based on label, weight, and previous attempts.
        CONTRADICTED = 100
        UNCERTAIN = 80
        NOT_DEMONSTRATED mandatory = 70
        NOT_DEMONSTRATED optional = 40
        DEMONSTRATED = 10
        """
        best_concept_id = None
        highest_priority = -1.0

        for state in concept_states:
            label = state.get("label", "NOT_DEMONSTRATED")
            is_mandatory = state.get("mandatory", True)
            weight = state.get("weight", 1.0)
            attempts = state.get("attempt_count", 0)

            if label == "CONTRADICTED":
                base_p = 100.0
            elif label == "UNCERTAIN":
                base_p = 80.0
            elif label == "NOT_DEMONSTRATED":
                base_p = 70.0 if is_mandatory else 40.0
            else:
                base_p = 10.0

            priority = base_p * weight / (1.0 + attempts)
            if priority > highest_priority:
                highest_priority = priority
                best_concept_id = state.get("concept_id")

        return best_concept_id
