import re
from thefuck.specific.git import git_support


@git_support
def match(command):
    return 'help' in command.script and ' is aliased to ' in command.output


@git_support
def get_new_command(command):
    aliased = re.findall(r"is aliased to [`']([^`']+)", command.output)
    if not aliased:
        return []
    return 'git help {}'.format(aliased[0].split(' ', 1)[0])
