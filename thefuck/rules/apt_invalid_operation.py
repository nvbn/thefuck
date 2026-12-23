import re
import subprocess
from thefuck.specific.apt import apt_available
from thefuck.specific.sudo import sudo_support
from thefuck.utils import for_app, eager, get_close_matches, replace_argument

enabled_by_default = apt_available

_invalid_operation = re.compile(r'Invalid operation (\S+)')

known_operations = ['autoclean', 'autoremove', 'build-dep', 'check', 'clean',
                    'dist-upgrade', 'download', 'edit-sources', 'full-upgrade',
                    'install', 'list', 'purge', 'reinstall', 'remove',
                    'satisfy', 'search', 'show', 'update', 'upgrade']


@sudo_support
@for_app('apt', 'apt-get', 'apt-cache')
def match(command):
    return _invalid_operation.search(command.output) is not None


@eager
def _parse_apt_operations(help_text_lines):
    is_commands_list = False
    for line in help_text_lines:
        line = line.decode().strip()
        if is_commands_list:
            if not line:
                continue
            operation = re.match(r'(\S+)\s+- ', line)
            if not operation:
                return
            yield operation.group(1)
        elif line.startswith('Basic commands:') \
                or line.startswith('Most used commands:'):
            is_commands_list = True


@eager
def _parse_apt_get_and_cache_operations(help_text_lines):
    is_commands_list = False
    for line in help_text_lines:
        line = line.decode().strip()
        if is_commands_list:
            if not line:
                return

            yield line.split()[0]
        elif line.startswith('Commands:') \
                or line.startswith('Most used commands:'):
            is_commands_list = True


def _get_operations(app):
    proc = subprocess.Popen([app, '--help'],
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    lines = proc.stdout.readlines()

    if app == 'apt':
        operations = _parse_apt_operations(lines)
    else:
        operations = _parse_apt_get_and_cache_operations(lines)

    return operations or known_operations


@sudo_support
def get_new_command(command):
    invalid_operation = _invalid_operation.search(command.output).group(1)

    if invalid_operation == 'uninstall':
        return [command.script.replace('uninstall', 'remove')]

    else:
        operations = _get_operations(command.script_parts[0])
        return [replace_argument(command.script, invalid_operation, operation)
                for operation in get_close_matches(invalid_operation,
                                                   operations)]
