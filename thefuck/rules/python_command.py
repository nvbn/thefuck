from thefuck import utils
from thefuck.specific.sudo import sudo_support


@sudo_support
def match(command):
    return (command.script_parts
            and command.script_parts[0].endswith('.py')
            and ('Permission denied' in command.output or
                 'command not found' in command.output))


@sudo_support
def get_new_command(command):
    for interpreter in ('python', 'python3'):
        if utils.which(interpreter):
            return interpreter + ' ' + command.script
    return []
