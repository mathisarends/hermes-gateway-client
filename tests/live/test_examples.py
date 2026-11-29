"""Every example, run as a user would run it, against a real Hermes gateway."""

import os

from .conftest import ROOT

EXAMPLES = ROOT / "examples"


def test_the_client_under_test_was_generated_for_this_hermes(run, application):
    program = (
        "import hermes_gateway_client as client, hermes_gateway_client.contract as c;"
        "print(client.__file__); print(c.HERMES_VERSION)"
    )
    location, version = run("-c", program).splitlines()
    assert str(application) in location
    assert version == os.environ["HERMES_VERSION"]


def test_chat_streams_an_answer(run):
    output = run(str(EXAMPLES / "chat.py"), "Hi")
    assert "Hello from the model" in output
    assert "status: complete" in output


def test_rpc_calls_typed_and_untyped_methods(run):
    output = run(str(EXAMPLES / "rpc.py"))
    assert "gateway: " in output
    assert "alive: True" in output
    assert "session: " in output
    assert "raw ping: {'ok': True}" in output


def test_a_denied_command_does_not_run(run, tmp_path):
    victim = tmp_path / "keep-me"
    victim.mkdir()
    output = run(str(EXAMPLES / "approvals.py"), "deny", "Please delete keep-me")
    assert "deny: rm -rf ./keep-me" in output
    assert "The tool answered:" in output
    assert victim.is_dir()


def test_an_approved_command_runs(run, tmp_path):
    victim = tmp_path / "build-output"
    victim.mkdir()
    output = run(str(EXAMPLES / "approvals.py"), "once", "Please delete build-output")
    assert "once: rm -rf ./build-output" in output
    assert not victim.exists()


def test_a_question_reaches_the_client_and_its_answer_the_agent(run):
    output = run(str(EXAMPLES / "approvals.py"), "deny", "Please ask me something")
    assert "answers: ['teal" in output
    assert "teal" in output.partition("The tool answered:")[2]


def test_the_generated_client_works_inside_an_application(run):
    output = run("-m", "stock_desk", "AAPL")
    assert "Hello from the model" in output
    assert os.environ["HERMES_VERSION"] in output
