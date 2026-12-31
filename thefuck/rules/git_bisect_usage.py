import re
from thefuck.utils import replace_command
from thefuck.specific.git import git_support


@git_support
def match(command):
    return ('bisect' in command.script_parts and
            'usage: git bisect' in command.output)


@git_support
def get_new_command(command):
    broken_matches = re.findall(r'git bisect ([^ $]*).*', command.script)
    usage_matches = re.findall(r'usage: git bisect \[([^\]]+)\]',
                               command.output)
    if not broken_matches or not broken_matches[0] or not usage_matches:
        return []
    broken = broken_matches[0]
    usage = usage_matches[0]
    return replace_command(command, broken, usage.split('|'))
