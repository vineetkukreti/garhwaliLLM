"""Project-specific exceptions that add context at system boundaries."""


class ConfigurationError(ValueError):
    """Raised when an experiment configuration is missing or inconsistent."""


class DatasetValidationError(ValueError):
    """Raised when input data cannot satisfy a pipeline contract."""


class ModelLoadError(RuntimeError):
    """Raised when a configured translation model cannot be loaded."""
