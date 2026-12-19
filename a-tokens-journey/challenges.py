"""Define reusable challenge records and the game's challenge set."""

from dataclasses import dataclass


@dataclass
class Challenge:
    """Store challenge content and validate a player's submitted answer."""

    challenge_id: str
    kind: str
    question: str
    answers: list[str]
    correct: str | list[str]
    explanation: str
    hint: str
    success_feedback: str = "Correct!"

    def validate(self, answer: str | list[str]) -> bool:
        """Return whether an answer matches this challenge's expected response."""
        if self.kind == "ordering":
            return isinstance(answer, list) and answer == self.correct
        return isinstance(answer, str) and answer == self.correct


def create_challenges() -> list[Challenge]:
    """Build the six educational challenges in gameplay order."""
    return [
        Challenge(
            "prompt_gate",
            "multiple_choice",
            "Prompt: 'Warm cookies taste wonderful.' Which token split is a plausible simplification?",
            [
                "warm | cookies | taste | wonderful",
                "w | ar | mcook | ies",
                "warmcookies | tastewonderful",
            ],
            "warm | cookies | taste | wonderful",
            "A tokenizer divides text according to learned rules; it may split words or merge pieces. Word-like pieces are only an illustrative example.",
            "Token pieces can resemble whole words, but real tokenizers may split words differently.",
        ),
        Challenge(
            "embedding_chamber",
            "matching",
            "A model receives token IDs. Which step turns those IDs into learned numerical vectors?",
            [
                "Training creates the text",
                "Embedding lookup maps IDs to vectors",
                "Deleting position information",
            ],
            "Embedding lookup maps IDs to vectors",
            "Token IDs select learned vectors from an embedding table. Positional information is added or represented separately so order is available.",
            "Look for the operation that maps token IDs to learned numerical vectors.",
        ),
        Challenge(
            "attention_labyrinth",
            "multiple_choice",
            "In 'The animal chased the ball because it was moving,' what does 'it' most plausibly refer to?",
            ["The animal", "The ball", "The word 'because'"],
            "The ball",
            "Context makes the ball a plausible referent because balls move, while language models evaluate such relationships probabilistically rather than using a universal rule.",
            "Ask which object is most naturally described as moving; the wording still leaves room for ambiguity.",
        ),
        Challenge(
            "transformation_forge",
            "ordering",
            "Arrange this simplified post-normalization block flow from left to right.",
            [
                "Feed-forward transform",
                "Residual connection",
                "Self-attention",
                "Normalization",
                "Residual connection",
                "Normalization",
            ],
            [
                "Self-attention",
                "Residual connection",
                "Normalization",
                "Feed-forward transform",
                "Residual connection",
                "Normalization",
            ],
            "For this simplified post-normalization example, attention is followed by a residual connection and normalization; then the feed-forward transform is followed by another residual connection and normalization. Transformer variants arrange these operations differently.",
            "Follow the two-part pattern: first self-attention, then residual connection, then normalization; next feed-forward transform, residual connection, and normalization. The residual connection comes before normalization in this example.",
        ),
        Challenge(
            "probability_crossroads",
            "multiple_choice",
            "Prompt: 'The sky is'. Which fictional candidate has the highest probability?",
            ["green: 5%", "clear: 20%", "blue: 65%", "dark: 10%"],
            "blue: 65%",
            "The model produces scores that can be converted to probabilities. Sampling may choose a lower-probability token instead of always choosing the highest one.",
            "Compare the percentages and choose the candidate with the largest value.",
        ),
        Challenge(
            "final_response",
            "ordering",
            "Arrange a coherent response to 'What makes a useful summary?'",
            ["Its main points.", "It keeps", "and omits minor details."],
            ["It keeps", "Its main points.", "and omits minor details."],
            "Generation repeats next-token prediction, appends each generated token to the context, and continues until a stopping condition is reached.",
            "Start with what the summary does, follow with what it keeps, then add what it leaves out.",
        ),
    ]
