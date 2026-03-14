from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from app.config import FRUSTRATED_THRESHOLD, HAPPY_THRESHOLD


class EmotionDetector:
    def __init__(self) -> None:
        self._analyser = SentimentIntensityAnalyzer()

    def detect_emotion(self, text: str) -> str:
        scores: dict[str, float] = self._analyser.polarity_scores(text)
        compound: float = scores["compound"]

        if compound >= HAPPY_THRESHOLD:
            return "HAPPY"
        if compound <= FRUSTRATED_THRESHOLD:
            return "FRUSTRATED"
        return "NEUTRAL"