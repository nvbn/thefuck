import pytest

unix = pytest.importorskip('thefuck.system.unix')


@pytest.mark.parametrize('find_executable_result, expected', [
    ('/usr/bin/xdg-open', 'xdg-open foo'),
    (None, 'open foo')])
def test_open_command(mocker, find_executable_result, expected):
    mocker.patch('thefuck.system.unix.find_executable',
                 return_value=find_executable_result)
    assert unix.open_command('foo') == expected
