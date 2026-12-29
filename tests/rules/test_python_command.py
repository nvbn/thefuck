import pytest
from thefuck.rules.python_command import match, get_new_command
from thefuck.types import Command


def test_match():
    assert match(Command('temp.py', 'Permission denied'))
    assert not match(Command('', ''))


@pytest.mark.parametrize('available, script, expected', [
    (['python'], './test.py', 'python ./test.py'),
    (['python', 'python3'], './test.py', 'python ./test.py'),
    (['python3'], './test.py "a b"', 'python3 ./test.py "a b"'),
    (['python3'], 'sudo ./test.py', 'sudo python3 ./test.py'),
    ([], './test.py', []),
])
def test_get_new_command(mocker, available, script, expected):
    mocker.patch('thefuck.utils.which', side_effect=lambda name: name in available)

    assert get_new_command(Command(script, 'Permission denied')) == expected
