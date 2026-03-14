"""
emotion_detector.py - VADER-based emotion classification.
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from app.config import FRUSTRATED_THRESHOLD, HAPPY_THRESHOLD


class EmotionDetector:
    """Classifies text into a discrete emotion using VADER sentiment analysis.

    Emotion labels:
      * HAPPY      — compound score ≥ 0.5
      * FRUSTRATED — compound score ≤ -0.5
      * NEUTRAL    — everything in between
    """

    def __init__(self) -> None:
        self._analyser = SentimentIntensityAnalyzer()

    def detect_emotion(self, text: str) -> str:
        """Analyse *text* and return one of HAPPY | NEUTRAL | FRUSTRATED.

        Args:
            text: The input text to analyse.

        Returns:
            A string emotion label.
        """
        scores: dict[str, float] = self._analyser.polarity_scores(text)
        compound: float = scores["compound"]

        if compound >= HAPPY_THRESHOLD:
            return "HAPPY"
        if compound <= FRUSTRATED_THRESHOLD:
            return "FRUSTRATED"
        return "NEUTRAL"
