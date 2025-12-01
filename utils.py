import math


class ELOSystem:
    """Professional ELO rating system"""

    K_FACTOR = 32

    @staticmethod
    def calculate_expected_score(rating1, rating2):
        """
        Calculate expected score (0-1)
        Formula: 1 / (1 + 10^((R2-R1)/400))
        """
        diff = rating2 - rating1
        expected = 1 / (1 + math.pow(10, diff / 400))
        return expected

    @staticmethod
    def calculate_elo_change(winner_rating, loser_rating, k_factor=None):
        """
        Calculate ELO change for winner and loser
        Returns tuple (winner_delta, loser_delta)
        """
        if k_factor is None:
            k_factor = ELOSystem.K_FACTOR

        winner_expected = ELOSystem.calculate_expected_score(winner_rating, loser_rating)
        loser_expected = ELOSystem.calculate_expected_score(loser_rating, winner_rating)

        winner_actual = 1.0
        loser_actual = 0.0

        winner_delta = k_factor * (winner_actual - winner_expected)
        loser_delta = k_factor * (loser_actual - loser_expected)

        winner_delta = round(winner_delta)
        loser_delta = round(loser_delta)

        return winner_delta, loser_delta

    @staticmethod
    def calculate_elo_draw(rating1, rating2, k_factor=None):
        """Calculate ELO change for draw"""
        if k_factor is None:
            k_factor = ELOSystem.K_FACTOR

        exp1 = ELOSystem.calculate_expected_score(rating1, rating2)
        exp2 = ELOSystem.calculate_expected_score(rating2, rating1)

        delta1 = k_factor * (0.5 - exp1)
        delta2 = k_factor * (0.5 - exp2)

        return round(delta1), round(delta2)