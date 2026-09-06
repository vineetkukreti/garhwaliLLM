"""Application services shared by HTTP and future interfaces."""

from .feedback import append_feedback, build_feedback_record

__all__ = ["append_feedback", "build_feedback_record"]
