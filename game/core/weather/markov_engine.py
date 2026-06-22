import random

class MarkovEngine:
    """
    Универсальный движок Цепей Маркова К-го порядка
    """
    def __init__(self, transition_matrix: dict, order: int = 1):
        self._matrix = transition_matrix
        self._order = order
        

    def get_next_state(self, current_history: tuple):
        """Возвращает следующее случайное состояние на основе переданной истории"""
        population, weights = self._matrix[current_history]
        return random.choices(population, weights=weights, k=1)[0]

    def predict_future_distribution(self, current_history: tuple, steps: int) -> dict:
        """
        Аналитическое прогнозирование
        """
        if len(current_history) != self._order:
            raise ValueError(f"История должна соответствовать порядку цепи")

        # На 0 этапе у нас есть 100 проц вероятность текущей истории
        history_probs = {current_history: 1.0}

        for _ in range(steps):
            next_history_probs = {}
            for hist, hist_prob in history_probs.items():
                if hist not in self._matrix:
                    continue
                population, weights = self._matrix[hist]
                for next_state, weight in zip(population, weights):
                    # Обновляем историю
                    new_hist = hist[1:] + (next_state,) if self._order > 1 else (next_state,)
                    next_history_probs[new_hist] = next_history_probs.get(new_hist, 0.0) + hist_prob * weight
            history_probs = next_history_probs

        # Упрощаем
        state_probs = {}
        for hist, prob in history_probs.items():
            last_state = hist[-1]
            state_probs[last_state] = state_probs.get(last_state, 0.0) + prob

        return {state: round(prob, 4) for state, prob in state_probs.items()}