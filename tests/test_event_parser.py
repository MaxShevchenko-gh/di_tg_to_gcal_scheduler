import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from event_parser import _month_from_word, parse_event_message


def test_full_month_name():
    event = parse_event_message('Алхіміки  ЧТ 18 грудня 2026 18-00\nbody')
    assert event.title == 'Алхіміки'
    assert (event.start_dt.year, event.start_dt.month, event.start_dt.day) == (2026, 12, 18)
    assert (event.start_dt.hour, event.start_dt.minute) == (18, 0)


def test_abbreviated_month_name():
    event = parse_event_message('Гра  СБ 21 листоп. 2026 13-00')
    assert event.start_dt.month == 11


def test_one_letter_typo_in_month():
    # Real post https://t.me/domigri/8574 wrote "гпудня" for "грудня".
    event = parse_event_message('Medieval era + Colony  ЧТ 17 гпудня 2026 18-00')
    assert event.title == 'Medieval era + Colony'
    assert (event.start_dt.month, event.start_dt.day) == (12, 17)


def test_ambiguous_typo_stays_unparsed():
    # "люп" is one letter from both "лют" (Feb) and "лип" (Jul).
    assert _month_from_word('люпого') is None


def test_unknown_month_word_is_unparsed():
    event = parse_event_message('Гра  ЧТ 17 абвгдя 2026 18-00')
    assert event.start_dt is None
    assert event.title == 'Гра  ЧТ 17 абвгдя 2026 18-00'
