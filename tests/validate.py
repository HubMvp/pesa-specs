from check import ROOT, read
from jsonschema import Draft202012Validator, FormatChecker

def reject(validator, message):
    if validator.is_valid(message):
        raise AssertionError(message)

for path in sorted((ROOT/'schemas/v1').glob('*.json')):
    schema = read(path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    msg = read(ROOT/'examples'/path.name)
    validator.validate(msg)
    reject(validator, dict(msg, v=2))
    reject(validator, dict(msg, device_id='../other'))
    reject(validator, dict(msg, extra=True))
    if path.stem == 'command':
        reject(validator, dict(msg, kind='release'))
        release = dict(msg, kind='release', target_command_id=msg['command_id'], command_id='lab-0002', seq=18)
        del release['value']
        validator.validate(release)
        reject(validator, dict(msg, kind='write_register'))
    if path.stem == 'telemetry':
        reject(validator, dict(msg, points=[dict(msg['points'][0], value=None)]))
    print(path.name, 'OK')
