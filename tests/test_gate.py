"""Lecture 08 quality gate tests using a deterministic model."""

import json

import pytest

from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel

from app import agent as agent_module
from app import gate

HIT = {"page_id": "lec02-main-p052", "lecture": 2, "page": 52, "content": "Se congelan los pesos base y se entrena la actualización."}
CASE = {"id": "lec02-lora", "question": "Según la clase 02, ¿qué parámetros mantiene fijos LoRA y cuáles entrena?", "expect_lecture": 2}


def fake_model(answer: str) -> FunctionModel:
    def respond(messages, info):
        searched = any(isinstance(p, ToolReturnPart) for m in messages for p in m.parts)
        if not searched:
            return ModelResponse(parts=[ToolCallPart("search_materials", {"query": "LoRA"})])
        return ModelResponse(parts=[TextPart(answer)])

    return FunctionModel(respond)


def test_citation_rule():
    searched, pages = ["search_materials"], {(2, 52)}
    assert gate.check_answer("Se congelan los pesos base y se entrena la actualización. (Lecture 2 · PDF traducido, p. 52)", searched, [], 2, pages)["citation"]
    assert gate.check_answer("Lecture 2 · PDF traducido, p. 51, p. 52", searched, [], 2, pages)["expected_lecture"]
    checks = gate.check_answer("Se congelan los pesos base y se entrena la actualización.", searched, [], 2, pages)
    assert not checks["citation"] and not checks["expected_lecture"]
    assert not gate.check_answer("Lecture 3 · PDF traducido, p. 12", searched, [], 2, pages)["expected_lecture"]


def test_case_passes_with_citation(monkeypatch):
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    r = gate.run_case(agent_module.agent, CASE, fake_model("Se congelan los pesos base y se entrena la actualización. (Lecture 2 · PDF traducido, p. 52)"))
    assert r["passed"]
    assert r["searches"] == 1 and r["requests"] == 2
    assert r["retrieved"] == [(2, 52)]


def test_case_result_can_be_saved_as_json(monkeypatch):
    """Results must be serializable for MLflow and baseline files."""
    from decimal import Decimal

    from pydantic_ai.usage import RunUsage

    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    monkeypatch.setattr(RunUsage, "cost", property(lambda self: Decimal("0.000123")), raising=False)
    r = gate.run_case(agent_module.agent, CASE, fake_model("Se congelan los pesos base y se entrena la actualización. (Lecture 2 · PDF traducido, p. 52)"))
    assert r["cost_usd"] == 0.000123
    metrics = gate.summarize([[r], [r]])
    assert metrics["latency_sec_median"] <= metrics["latency_sec_max"]
    json.dumps({"rounds": [[r]], "metrics": metrics})


def test_case_fails_without_citation(monkeypatch):
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    r = gate.run_case(agent_module.agent, CASE, fake_model("Se congelan los pesos base y se entrena la actualización."))
    assert not r["passed"]
    assert not r["checks"]["citation"] and r["checks"]["searched"]


def test_search_error_is_detected(monkeypatch):
    def broken(*args, **kwargs):
        raise FileNotFoundError("Missing search database.")

    monkeypatch.setattr("app.retrieval.search", broken)
    r = gate.run_case(agent_module.agent, CASE, fake_model("Lecture 2 · PDF traducido, p. 52"))
    assert not r["checks"]["no_search_error"] and not r["passed"]


def test_fingerprint_detects_instruction_change(monkeypatch):
    config = gate.load_gate_config()
    before = gate.fingerprint(agent_module, config)
    monkeypatch.setattr(agent_module, "INSTRUCTIONS", agent_module.INSTRUCTIONS + "- Use a polite tone.\n")
    after = gate.fingerprint(agent_module, config)
    assert gate.changed_categories(after, before) == ['Instrucciones']


def test_regression_cases_are_well_formed():
    """Reject malformed regression cases in stage 0."""
    config = gate.load_gate_config()
    assert config["eval_set_version"].startswith("v")
    cases = gate.load_cases(config)
    assert cases
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "Duplicate case IDs"
    for c in cases:
        assert c["question"].strip()
        assert isinstance(c["expect_lecture"], int) and 1 <= c["expect_lecture"] <= 13
    json.dumps(cases, ensure_ascii=False)


def test_display_page_matches_the_translated_reference(monkeypatch):
    citation = 'Lecture 2 · PDF traducido, p. 75'
    hit = {**HIT, "citation": citation}
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [hit])
    result = gate.run_case(agent_module.agent, CASE, fake_model(citation))
    assert result["passed"]
    assert result["retrieved"] == [(2, 75)]


def test_primary_citation_with_a_linked_translation():
    citation = 'Lecture 2 · original japonés p. 52 · PDF traducido p.75'
    match = gate.CITATION.search(citation)
    assert (int(match["lecture"]), int(match["page"])) == (2, 52)


@pytest.mark.parametrize(
    "answer, expect_lecture, retrieved, expected",
    [
        pytest.param(
            "Lecture 2, p. 52",
            2, {(2, 52)}, True,
            id="TC01-valid-page",
        ),
        pytest.param(
            "Lecture 2, p. 99",
            2, {(2, 52)}, False,
            id="TC02-unretrieved-page",
        ),
        pytest.param(
            "Lecture 2 · PDF p.51, p.52",
            2, {(2, 51), (2, 52)}, True,
            id="TC03-valid-page-list",
        ),
        pytest.param(
            "Lecture 2, p. 51, p. 99",
            2, {(2, 51), (2, 52)}, False,
            id="TC04-invalid-page-list",
        ),
        pytest.param(
            "Lecture 2, p. 51, 52",
            2, {(2, 51), (2, 52)}, True,
            id="TC05-valid-short-list",
        ),
        pytest.param(
            "Lecture 2, p. 51, 99",
            2, {(2, 51), (2, 52)}, False,
            id="TC06-invalid-short-list",
        ),
        pytest.param(
            "Lecture 2, página 52",
            2, {(2, 52)}, True,
            id="TC07-spanish-pagina",
        ),
        pytest.param(
            "Lecture 2, pág. 52",
            2, {(2, 52)}, True,
            id="TC08-spanish-pag",
        ),
        pytest.param(
            "Lecture 1, págs. 34, 52-54",
            1, {(1, 34), (1, 52), (1, 53), (1, 54)}, True,
            id="TC09-valid-page-range",
        ),
        pytest.param(
            "Lecture 1, págs. 34, 52-54",
            1, {(1, 34), (1, 52), (1, 54)}, False,
            id="TC10-incomplete-page-range",
        ),
        pytest.param(
            "Lecture 2, page 52",
            2, {(2, 52)}, True,
            id="TC11-english-page",
        ),
        pytest.param(
            "LoRA mantiene fijos los pesos originales.",
            2, {(2, 52)}, False,
            id="TC12-no-citation",
        ),
        pytest.param(
            "Lecture 2, p.",
            2, {(2, 52)}, False,
            id="TC13-missing-page-number",
        ),
        pytest.param(
            "Lecture 2, p. 52",
            2, set(), False,
            id="TC14-empty-retrieved",
        ),
        pytest.param(
            "Lecture 3, p. 52",
            3, {(2, 52)}, False,
            id="TC15-wrong-retrieved-lecture",
        ),
        pytest.param(
            "Lecture 2, p. 52. Lecture 2, p. 52.",
            2, {(2, 52)}, True,
            id="TC16-duplicate-citations",
        ),
        pytest.param(
            "Lecture 2, p. 52. Lecture 3, p. 12.",
            2, {(2, 52), (3, 12)}, True,
            id="TC17-valid-multiple-lectures",
        ),
        pytest.param(
            "Lecture 2, p. 52. Lecture 3, p. 99.",
            2, {(2, 52), (3, 12)}, False,
            id="TC18-invalid-multiple-lectures",
        ),
        pytest.param(
            "Lecture 2 · original japonés p. 52 · PDF traducido p.75",
            2, {(2, 52)}, True,
            id="TC19-primary-citation-page",
        ),
        pytest.param(
            "Lecture 2 · original japonés p. 52 · PDF traducido p.75",
            2, {(2, 75)}, False,
            id="TC20-linked-translation-only",
        ),
    ],
)
def test_cited_pages_retrieved(
    answer, expect_lecture, retrieved, expected
):
    checks = gate.check_answer(
        answer,
        ["search_materials"],
        [],
        expect_lecture,
        retrieved,
    )

    assert checks["cited_pages_retrieved"] is expected


@pytest.mark.parametrize(
    "answer, called, search_errors, expect_lecture, retrieved, expected",
    [
        pytest.param(
            "Lecture 2, p. 52",
            ["search_materials"], [], 2, {(2, 52)},
            (True, True, True, True, True),
            id="TC21-all-rules-pass",
        ),
        pytest.param(
            "Lecture 2, p. 52",
            [], [], 2, {(2, 52)},
            (True, False, True, True, True),
            id="TC22-search-not-called",
        ),
        pytest.param(
            "Lecture 2, p. 52",
            ["search_materials"], ["Search failed"], 2, {(2, 52)},
            (True, True, False, True, True),
            id="TC23-search-error",
        ),
        pytest.param(
            "Lecture 3, p. 12",
            ["search_materials"], [], 2, {(3, 12)},
            (True, True, True, False, True),
            id="TC24-unexpected-lecture",
        ),
        pytest.param(
            "Lecture 2, p. 99",
            ["search_materials"], [], 2, {(2, 52)},
            (True, True, True, True, False),
            id="TC25-unretrieved-citation",
        ),
    ],
)
def test_quality_gate_rules(
    answer, called, search_errors, expect_lecture, retrieved, expected
):
    checks = gate.check_answer(
        answer, called, search_errors, expect_lecture, retrieved
    )

    expected_checks = dict(zip(
        [
            "citation",
            "searched",
            "no_search_error",
            "expected_lecture",
            "cited_pages_retrieved",
        ],
        expected,
    ))

    assert checks == expected_checks
    assert all(checks.values()) == all(expected)


def test_case_fails_with_unretrieved_citation(monkeypatch):
    monkeypatch.setattr(
        "app.retrieval.search",
        lambda *args, **kwargs: [HIT],
    )

    result = gate.run_case(
        agent_module.agent,
        CASE,
        fake_model("Lecture 2 · PDF traducido, p. 99"),
    )

    assert result["retrieved"] == [(2, 52)]
    assert result["checks"]["citation"]
    assert result["checks"]["searched"]
    assert result["checks"]["no_search_error"]
    assert result["checks"]["expected_lecture"]
    assert not result["passed"]
    assert not result["checks"]["cited_pages_retrieved"]


def test_cited_pages_retrieved_rate(monkeypatch):
    monkeypatch.setattr(
        "app.retrieval.search",
        lambda *args, **kwargs: [HIT],
    )

    valid = gate.run_case(
        agent_module.agent,
        CASE,
        fake_model("Lecture 2, p. 52"),
    )

    invalid = gate.run_case(
        agent_module.agent,
        CASE,
        fake_model("Lecture 2, p. 99"),
    )

    metrics = gate.summarize([[valid, invalid]])

    assert metrics["citation_rate"] == 1.0
    assert metrics["cited_pages_retrieved_rate"] == 0.5
    assert metrics["pass_rate"] == 0.5


def test_gate_rule_configuration_is_consistent():
    config = gate.load_gate_config()

    checks = gate.check_answer(
        "Lecture 2, p. 52",
        ["search_materials"],
        [],
        2,
        {(2, 52)},
    )

    assert "cited_pages_retrieved" in checks
    assert set(config["checks"]) == set(checks)
    assert set(gate.CHECK_NAMES) == set(checks)