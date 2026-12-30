import pytest
from pydantic import ValidationError
from app.schemas import NoteRequest


def test_valid_note_request():
    request = NoteRequest(note="Complete the backend API by Friday.")
    assert request.note == "Complete the backend API by Friday."


def test_empty_note_rejected():
    with pytest.raises(ValidationError):
        NoteRequest(note="")


def test_whitespace_rejected():
    with pytest.raises(ValidationError):
        NoteRequest(note="  ")


def test_long_note_rejected():
    with pytest.raises(ValidationError):
        NoteRequest(note="a" * 10001)